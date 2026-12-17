from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from catalogue_storage import (
    CatalogueIntegrityError,
    bucket_for,
    load_catalogue_rows,
    load_sharded_catalogue,
    write_catalogue,
)


class CatalogueStorageTests(unittest.TestCase):
    def sample_rows(self):
        return [
            {"repository_id": "001", "full_name": "owner/one", "score": 9},
            {"repository_id": "002", "full_name": "owner/two", "score": 8},
            {"repository_id": "003", "full_name": "owner/three", "score": 7},
            {"full_name": "legacy/fallback", "score": 6},
        ]

    def write(self, rows, root, run_id="20261217T120000Z"):
        return write_catalogue(
            rows,
            root,
            run_id=run_id,
            classifier_version="2.3-workflow-template-collection-gated",
            created_at="2026-12-17T12:00:00Z",
            bucket_count=128,
            legacy_jsonl_path=root / "repositories.jsonl",
        )

    def test_round_trip_is_lossless_and_manifest_is_complete(self):
        rows = self.sample_rows()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.write(rows, root)
            loaded = load_sharded_catalogue(root)
            self.assertEqual(
                {row["full_name"]: row for row in loaded},
                {row["full_name"]: row for row in rows},
            )
            self.assertEqual(manifest["total_records"], 4)
            self.assertEqual(manifest["unique_identity_count"], 4)
            self.assertEqual(manifest["unique_repository_id_count"], 3)
            self.assertEqual(manifest["fallback_identity_count"], 1)
            self.assertEqual(manifest["bucket_count"], 128)
            self.assertEqual(manifest["shard_count"], len(manifest["shards"]))
            self.assertFalse((root / "repositories.jsonl").exists())
            self.assertTrue((root / manifest["compressed_export"]["path"]).exists())

    def test_bucket_is_stable_when_owner_name_changes_but_repository_id_does_not(self):
        original = {"repository_id": "987654321", "full_name": "old-owner/project"}
        renamed = {"repository_id": "987654321", "full_name": "new-owner/project"}
        self.assertEqual(bucket_for(original), bucket_for(renamed))

    def test_different_repository_ids_preserve_owner_name_reuse_history(self):
        rows = [
            {"repository_id": "100", "full_name": "same/name", "repository_lifecycle_state": "SUPERSEDED_NAME_REUSE"},
            {"repository_id": "200", "full_name": "same/name", "repository_lifecycle_state": "ACTIVE"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write(rows, root)
            loaded = load_sharded_catalogue(root)
            self.assertEqual({row["repository_id"] for row in loaded}, {"100", "200"})

    def test_duplicate_immutable_identity_is_rejected_before_temp_files_are_created(self):
        rows = [
            {"repository_id": "123", "full_name": "owner/a"},
            {"repository_id": "123", "full_name": "owner/b"},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(CatalogueIntegrityError):
                self.write(rows, root)
            self.assertFalse((root / "shards" / "generations").exists())

    def test_corrupt_shard_checksum_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.write(self.sample_rows(), root)
            target = root / manifest["shards"][0]["path"]
            target.write_bytes(target.read_bytes() + b" ")
            with self.assertRaises(CatalogueIntegrityError):
                load_sharded_catalogue(root)

    def test_corrupt_compressed_export_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = self.write(self.sample_rows(), root)
            target = root / manifest["compressed_export"]["path"]
            target.write_bytes(target.read_bytes() + b"broken")
            with self.assertRaises(CatalogueIntegrityError):
                load_sharded_catalogue(root)

    def test_manifest_presence_is_authoritative_and_corruption_never_falls_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "repositories.jsonl").write_text(
                json.dumps({"repository_id": "legacy", "full_name": "fallback/legacy"}) + "\n",
                encoding="utf-8",
            )
            (root / "CATALOG_MANIFEST.json").write_text("{broken", encoding="utf-8")
            with self.assertRaises(CatalogueIntegrityError):
                load_catalogue_rows(root, root / "repositories.jsonl")

    def test_legacy_jsonl_is_used_only_when_no_manifest_exists(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            legacy = root / "repositories.jsonl"
            rows = self.sample_rows()
            legacy.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
            loaded = load_catalogue_rows(root, legacy)
            self.assertEqual(len(loaded), len(rows))

    def test_previous_generation_is_retained_until_next_generation_is_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self.write(self.sample_rows(), root, run_id="run-one")
            first_dir = root / "shards" / "generations" / first["generation_dir"]
            updated = self.sample_rows() + [{"repository_id": "004", "full_name": "owner/four"}]
            second = self.write(updated, root, run_id="run-two")
            self.assertTrue(first_dir.exists())
            self.assertEqual(second["previous_generation_dir"], first["generation_dir"])
            self.assertEqual(len(load_sharded_catalogue(root)), 5)

    def test_failed_manifest_publish_preserves_previous_generation_pointer(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self.write(self.sample_rows(), root, run_id="run-one")
            manifest_before = (root / "CATALOG_MANIFEST.json").read_bytes()
            updated = self.sample_rows() + [{"repository_id": "004", "full_name": "owner/four"}]
            with patch("catalogue_storage._atomic_write", side_effect=OSError("simulated publish interruption")):
                with self.assertRaises(OSError):
                    self.write(updated, root, run_id="run-two")
            self.assertEqual((root / "CATALOG_MANIFEST.json").read_bytes(), manifest_before)
            self.assertEqual(len(load_sharded_catalogue(root)), 4)
            self.assertTrue((root / "shards" / "generations" / first["generation_dir"]).exists())

    def test_gzip_export_is_deterministic_for_same_records(self):
        rows = self.sample_rows()
        with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
            m1 = self.write(rows, Path(tmp1), run_id="same")
            m2 = self.write(list(reversed(rows)), Path(tmp2), run_id="same")
            p1 = Path(tmp1) / m1["compressed_export"]["path"]
            p2 = Path(tmp2) / m2["compressed_export"]["path"]
            self.assertEqual(hashlib.sha256(p1.read_bytes()).hexdigest(), hashlib.sha256(p2.read_bytes()).hexdigest())

    def test_shard_manifest_hashes_are_deterministic_for_same_records(self):
        rows = self.sample_rows()
        with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
            first = self.write(rows, Path(tmp1), run_id="deterministic")
            second = self.write(list(reversed(rows)), Path(tmp2), run_id="deterministic")
            self.assertEqual(first["shards"], second["shards"])
            self.assertEqual(first["aggregate_shards_sha256"], second["aggregate_shards_sha256"])

    def test_writer_fails_closed_when_existing_manifest_is_corrupt(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self.write(self.sample_rows(), root, run_id="run-one")
            manifest_path = root / "CATALOG_MANIFEST.json"
            manifest_path.write_text("{broken", encoding="utf-8")
            updated = self.sample_rows() + [{"repository_id": "004", "full_name": "owner/four"}]
            with self.assertRaises(CatalogueIntegrityError):
                self.write(updated, root, run_id="run-two")
            self.assertEqual(manifest_path.read_text(encoding="utf-8"), "{broken")
            self.assertTrue((root / "shards" / "generations" / first["generation_dir"]).exists())
            self.assertFalse((root / "shards" / "generations" / "gen-run-two").exists())
            self.assertFalse((root / "shards" / "generations" / ".tmp-run-two").exists())

    def test_only_current_and_previous_generations_are_retained_after_three_scans(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first = self.write(self.sample_rows(), root, run_id="run-one")
            second_rows = self.sample_rows() + [{"repository_id": "004", "full_name": "owner/four"}]
            second = self.write(second_rows, root, run_id="run-two")
            third_rows = second_rows + [{"repository_id": "005", "full_name": "owner/five"}]
            third = self.write(third_rows, root, run_id="run-three")
            generations = root / "shards" / "generations"
            self.assertFalse((generations / first["generation_dir"]).exists())
            self.assertTrue((generations / second["generation_dir"]).exists())
            self.assertTrue((generations / third["generation_dir"]).exists())
            self.assertEqual(third["previous_generation_dir"], second["generation_dir"])
            self.assertEqual(len(load_sharded_catalogue(root)), 6)
            retained = {child.name for child in generations.iterdir()
                        if child.is_dir() and not child.name.startswith(".tmp-")}
            self.assertEqual(retained, {second["generation_dir"], third["generation_dir"]})


if __name__ == "__main__":
    unittest.main()
