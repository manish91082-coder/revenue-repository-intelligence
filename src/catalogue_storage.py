from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import shutil
import tempfile
from pathlib import Path
from typing import Any, Iterable

MANIFEST_NAME = "CATALOG_MANIFEST.json"
DEFAULT_BUCKET_COUNT = 128
SCHEMA_VERSION = "1.0"
PARTITION_ALGORITHM = "sha256-repository-id-prefix32-mod-bucket-count-v1"


class CatalogueIntegrityError(RuntimeError):
    """Raised when a manifest-backed catalogue cannot be verified completely."""


def identity_key(record: dict[str, Any]) -> str:
    repository_id = record.get("repository_id")
    if repository_id not in (None, ""):
        return f"id:{str(repository_id)}"
    full_name = str(record.get("full_name") or "").strip().lower()
    if not full_name:
        raise CatalogueIntegrityError("Catalogue row has neither repository_id nor full_name")
    return f"name:{full_name}"


def bucket_for(record: dict[str, Any], bucket_count: int = DEFAULT_BUCKET_COUNT) -> int:
    if bucket_count <= 0:
        raise ValueError("bucket_count must be positive")
    repository_id = record.get("repository_id")
    if repository_id not in (None, ""):
        partition_key = str(repository_id)
    else:
        full_name = str(record.get("full_name") or "").strip().lower()
        if not full_name:
            raise CatalogueIntegrityError("Cannot partition row without repository_id or full_name")
        partition_key = f"name:{full_name}"
    digest = hashlib.sha256(partition_key.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % bucket_count


def _json_line(record: dict[str, Any]) -> bytes:
    return (json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_name, path)
        try:
            dir_fd = os.open(path.parent, os.O_RDONLY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        except OSError:
            # Some filesystems do not support directory fsync; file fsync + atomic
            # replace still provide the required visibility guarantee there.
            pass
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def _safe_generation_path(catalog_dir: Path, relative_path: str, generation_dir: str) -> Path:
    relative = Path(relative_path)
    if relative.is_absolute() or ".." in relative.parts:
        raise CatalogueIntegrityError(f"Unsafe shard path in manifest: {relative_path}")
    if len(relative.parts) != 4 or relative.parts[:2] != ("shards", "generations"):
        raise CatalogueIntegrityError(f"Path is outside the generation directory: {relative_path}")
    if relative.parts[2] != generation_dir:
        raise CatalogueIntegrityError(f"File belongs to an unexpected generation: {relative_path}")
    base = catalog_dir.resolve()
    target = (catalog_dir / relative).resolve()
    try:
        target.relative_to(base)
    except ValueError as exc:
        raise CatalogueIntegrityError(f"Path escapes catalogue root: {relative_path}") from exc
    return target


def load_sharded_catalogue(catalog_dir: Path | str) -> list[dict[str, Any]]:
    catalog_dir = Path(catalog_dir)
    manifest_path = catalog_dir / MANIFEST_NAME
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CatalogueIntegrityError(f"Cannot read catalogue manifest: {exc}") from exc

    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise CatalogueIntegrityError("Unsupported catalogue manifest schema")
    if manifest.get("partition_algorithm") != PARTITION_ALGORITHM:
        raise CatalogueIntegrityError("Unsupported catalogue partition algorithm")

    bucket_count = manifest.get("bucket_count")
    if not isinstance(bucket_count, int) or bucket_count <= 0:
        raise CatalogueIntegrityError("Invalid bucket_count in catalogue manifest")
    generation_dir = manifest.get("generation_dir")
    if not isinstance(generation_dir, str) or not re.fullmatch(r"gen-[A-Za-z0-9._-]{1,100}", generation_dir):
        raise CatalogueIntegrityError("Invalid generation_dir in catalogue manifest")

    shards = manifest.get("shards")
    if not isinstance(shards, list):
        raise CatalogueIntegrityError("Manifest shards must be a list")
    if manifest.get("shard_count") != len(shards):
        raise CatalogueIntegrityError("Manifest shard_count does not match shard entries")

    export = manifest.get("compressed_export")
    if not isinstance(export, dict) or not isinstance(export.get("path"), str):
        raise CatalogueIntegrityError("Manifest compressed_export entry is missing or malformed")
    export_path = _safe_generation_path(catalog_dir, export["path"], generation_dir)
    try:
        export_raw = export_path.read_bytes()
    except OSError as exc:
        raise CatalogueIntegrityError(f"Missing or unreadable compressed export: {exc}") from exc
    if len(export_raw) != export.get("byte_count") or _sha256(export_raw) != export.get("sha256"):
        raise CatalogueIntegrityError("Compressed export byte-count or SHA-256 mismatch")
    try:
        with gzip.GzipFile(fileobj=io.BytesIO(export_raw), mode="rb") as gz:
            export_line_count = sum(1 for _ in gz)
    except (OSError, EOFError) as exc:
        raise CatalogueIntegrityError(f"Compressed export is not a valid gzip JSONL archive: {exc}") from exc
    if export_line_count != manifest.get("total_records"):
        raise CatalogueIntegrityError("Compressed export record count mismatch")

    rows: list[dict[str, Any]] = []
    seen_identities: set[str] = set()
    seen_paths: set[str] = set()
    seen_buckets: set[int] = set()
    shard_digests: list[str] = []

    for item in shards:
        if not isinstance(item, dict):
            raise CatalogueIntegrityError("Malformed shard entry")
        relative_path = item.get("path")
        bucket = item.get("bucket")
        if not isinstance(relative_path, str) or not isinstance(bucket, int) or not (0 <= bucket < bucket_count):
            raise CatalogueIntegrityError("Shard path or bucket is invalid")
        if relative_path in seen_paths or bucket in seen_buckets:
            raise CatalogueIntegrityError("Duplicate shard path or bucket in manifest")
        seen_paths.add(relative_path)
        seen_buckets.add(bucket)
        path = _safe_generation_path(catalog_dir, relative_path, generation_dir)
        try:
            raw = path.read_bytes()
        except OSError as exc:
            raise CatalogueIntegrityError(f"Missing or unreadable shard {relative_path}: {exc}") from exc

        digest = _sha256(raw)
        if digest != item.get("sha256"):
            raise CatalogueIntegrityError(f"SHA-256 mismatch for shard {relative_path}")
        if len(raw) != item.get("byte_count"):
            raise CatalogueIntegrityError(f"Byte-count mismatch for shard {relative_path}")
        shard_digests.append(f"{bucket}:{digest}")

        if raw and not raw.endswith(b"\n"):
            raise CatalogueIntegrityError(f"Shard does not end with a newline: {relative_path}")
        shard_rows = 0
        for line_number, line in enumerate(raw.splitlines(), start=1):
            if not line:
                raise CatalogueIntegrityError(f"Blank row in shard {relative_path}:{line_number}")
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                raise CatalogueIntegrityError(f"Invalid JSON in shard {relative_path}:{line_number}") from exc
            if not isinstance(record, dict):
                raise CatalogueIntegrityError(f"Non-object row in shard {relative_path}:{line_number}")
            key = identity_key(record)
            if key in seen_identities:
                raise CatalogueIntegrityError(f"Duplicate catalogue identity: {key}")
            seen_identities.add(key)
            if bucket_for(record, bucket_count) != bucket:
                raise CatalogueIntegrityError(f"Record in wrong shard: {key}")
            rows.append(record)
            shard_rows += 1

        if shard_rows != item.get("record_count"):
            raise CatalogueIntegrityError(f"Record-count mismatch for shard {relative_path}")

    aggregate = _sha256("\n".join(shard_digests).encode("utf-8"))
    if aggregate != manifest.get("aggregate_shards_sha256"):
        raise CatalogueIntegrityError("Aggregate shard checksum mismatch")
    if len(rows) != manifest.get("total_records"):
        raise CatalogueIntegrityError("Total catalogue record count mismatch")
    if len(seen_identities) != manifest.get("unique_identity_count"):
        raise CatalogueIntegrityError("Unique catalogue identity count mismatch")
    unique_ids = {str(row.get("repository_id")) for row in rows if row.get("repository_id") not in (None, "")}
    fallback_count = sum(1 for row in rows if row.get("repository_id") in (None, ""))
    if len(unique_ids) != manifest.get("unique_repository_id_count"):
        raise CatalogueIntegrityError("Unique repository ID count mismatch")
    if fallback_count != manifest.get("fallback_identity_count"):
        raise CatalogueIntegrityError("Fallback identity count mismatch")

    return rows


def load_catalogue_rows(catalog_dir: Path | str, legacy_jsonl_path: Path | str) -> list[dict[str, Any]]:
    catalog_dir = Path(catalog_dir)
    manifest_path = catalog_dir / MANIFEST_NAME
    if manifest_path.exists():
        # Manifest presence is authoritative. Any corruption fails closed; never fall back
        # to a potentially stale legacy JSONL catalogue.
        return load_sharded_catalogue(catalog_dir)

    legacy_path = Path(legacy_jsonl_path)
    if not legacy_path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for line in legacy_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            # Preserve the legacy scanner's conservative behavior for historical files.
            continue
        if isinstance(row, dict):
            rows.append(row)
    return rows


def write_catalogue(
    records: Iterable[dict[str, Any]],
    catalog_dir: Path | str,
    run_id: str,
    classifier_version: str,
    created_at: str,
    bucket_count: int = DEFAULT_BUCKET_COUNT,
    legacy_jsonl_path: Path | str | None = None,
) -> dict[str, Any]:
    catalog_dir = Path(catalog_dir)
    if bucket_count <= 0:
        raise ValueError("bucket_count must be positive")
    rows = [dict(row) for row in records]

    safe_run_id = re.sub(r"[^A-Za-z0-9._-]", "-", str(run_id))[:80]
    if not safe_run_id:
        raise ValueError("run_id must contain at least one safe filename character")
    generation_dir = f"gen-{safe_run_id}"
    manifest_path = catalog_dir / MANIFEST_NAME
    old_manifest: dict[str, Any] = {}
    old_manifest_bytes: bytes | None = None
    if manifest_path.exists():
        # Do not replace a corrupt existing generation with a new pointer silently.
        load_sharded_catalogue(catalog_dir)
        old_manifest_bytes = manifest_path.read_bytes()
        old_manifest = json.loads(old_manifest_bytes)
    previous_generation = old_manifest.get("generation_dir")
    if previous_generation == generation_dir:
        raise CatalogueIntegrityError("run_id already names the current generation; use a unique scan ID")

    # Validate all logical identities before creating any temporary filesystem state.
    buckets: dict[int, list[dict[str, Any]]] = {}
    seen: set[str] = set()
    unique_repository_ids: set[str] = set()
    fallback_count = 0
    for record in rows:
        key = identity_key(record)
        if key in seen:
            raise CatalogueIntegrityError(f"Duplicate catalogue identity while writing: {key}")
        seen.add(key)
        if record.get("repository_id") in (None, ""):
            fallback_count += 1
        else:
            unique_repository_ids.add(str(record.get("repository_id")))
        bucket = bucket_for(record, bucket_count)
        buckets.setdefault(bucket, []).append(record)

    generation_root = catalog_dir / "shards" / "generations"
    generation_root.mkdir(parents=True, exist_ok=True)
    temp_root = generation_root / f".tmp-{safe_run_id}"
    final_root = generation_root / generation_dir
    if temp_root.exists():
        shutil.rmtree(temp_root)
    temp_root.mkdir(parents=True)

    shard_entries: list[dict[str, Any]] = []
    shard_digests: list[str] = []
    manifest_published = False
    try:
        for bucket in sorted(buckets):
            bucket_rows = sorted(buckets[bucket], key=identity_key)
            raw = b"".join(_json_line(row) for row in bucket_rows)
            filename = f"{bucket:03d}.jsonl"
            (temp_root / filename).write_bytes(raw)
            digest = _sha256(raw)
            relative_path = f"shards/generations/{generation_dir}/{filename}"
            shard_entries.append({
                "bucket": bucket,
                "path": relative_path,
                "record_count": len(bucket_rows),
                "byte_count": len(raw),
                "sha256": digest,
            })
            shard_digests.append(f"{bucket}:{digest}")

        # Write a generation-specific, deterministic compressed export while still staged.
        # This keeps the export referenced by the previous manifest immutable until switch.
        staged_export = temp_root / "repositories.jsonl.gz"
        with staged_export.open("wb") as raw_file:
            with gzip.GzipFile(filename="", mode="wb", fileobj=raw_file, mtime=0) as gz:
                for record in sorted(rows, key=identity_key):
                    gz.write(_json_line(record))
            raw_file.flush()
            os.fsync(raw_file.fileno())

        # Verify all staged data before the directory and manifest become public.
        staged_count = 0
        staged_ids: set[str] = set()
        for item in shard_entries:
            raw = (temp_root / Path(item["path"]).name).read_bytes()
            if _sha256(raw) != item["sha256"] or len(raw) != item["byte_count"]:
                raise CatalogueIntegrityError("Staged shard integrity check failed")
            for line in raw.splitlines():
                row = json.loads(line)
                staged_ids.add(identity_key(row))
                staged_count += 1
        if staged_count != len(rows) or staged_ids != seen:
            raise CatalogueIntegrityError("Staged catalogue is not a lossless representation")

        staged_gzip = gzip.decompress(staged_export.read_bytes())
        expected_gzip = b"".join(_json_line(row) for row in sorted(rows, key=identity_key))
        if staged_gzip != expected_gzip:
            raise CatalogueIntegrityError("Staged compressed export is not record-for-record equivalent")

        if final_root.exists():
            shutil.rmtree(final_root)
        os.replace(temp_root, final_root)

        export_path = final_root / "repositories.jsonl.gz"
        manifest = {
            "schema_version": SCHEMA_VERSION,
            "partition_algorithm": PARTITION_ALGORITHM,
            "bucket_count": bucket_count,
            "generation_dir": generation_dir,
            "previous_generation_dir": previous_generation,
            "run_id": str(run_id),
            "classifier_version": classifier_version,
            "created_at": created_at,
            "total_records": len(rows),
            "unique_identity_count": len(seen),
            "unique_repository_id_count": len(unique_repository_ids),
            "fallback_identity_count": fallback_count,
            "shard_count": len(shard_entries),
            "aggregate_shards_sha256": _sha256("\n".join(shard_digests).encode("utf-8")),
            "compressed_export": {
                "path": f"shards/generations/{generation_dir}/repositories.jsonl.gz",
                "byte_count": export_path.stat().st_size,
                "sha256": _sha256(export_path.read_bytes()),
            },
            "shards": shard_entries,
        }
        # Manifest is the sole current-generation pointer and is written last.
        _atomic_write(manifest_path, (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        manifest_published = True

        try:
            loaded_rows = load_sharded_catalogue(catalog_dir)
            if len(loaded_rows) != len(rows):
                raise CatalogueIntegrityError("Post-publish catalogue verification failed")
        except Exception:
            # Roll back the pointer if a post-publish integrity check unexpectedly fails.
            if old_manifest_bytes is not None:
                _atomic_write(manifest_path, old_manifest_bytes)
            else:
                manifest_path.unlink(missing_ok=True)
            manifest_published = False
            raise

        if legacy_jsonl_path is not None:
            Path(legacy_jsonl_path).unlink(missing_ok=True)

        # Keep current and immediately previous generation; older artifacts stay recoverable
        # in Git history and Actions artifacts.
        keep = {generation_dir}
        if previous_generation:
            keep.add(previous_generation)
        for child in generation_root.iterdir():
            if child.is_dir() and child.name not in keep:
                shutil.rmtree(child, ignore_errors=True)

        return manifest
    except Exception:
        if temp_root.exists():
            shutil.rmtree(temp_root, ignore_errors=True)
        # An unreferenced final directory is safe to remove. Never remove a directory named
        # by the currently published manifest.
        if final_root.exists() and not manifest_published:
            shutil.rmtree(final_root, ignore_errors=True)
        raise
