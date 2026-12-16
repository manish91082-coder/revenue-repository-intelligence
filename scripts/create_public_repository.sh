#!/usr/bin/env bash
set -Eeuo pipefail

OWNER="manish91082-coder"
REPO="revenue-repository-intelligence"
FULL_NAME="${OWNER}/${REPO}"
REMOTE_URL="https://github.com/${FULL_NAME}.git"
DESCRIPTION="Automated discovery, classification and evidence-led catalog of public GitHub repositories with revenue-related capabilities."

fail() { printf 'ERROR: %s\n' "$1" >&2; exit 1; }
command -v gh >/dev/null 2>&1 || fail "GitHub CLI (gh) is required. Run this inside an authenticated GitHub Codespace."
command -v git >/dev/null 2>&1 || fail "git is required."
command -v python3 >/dev/null 2>&1 || fail "python3 is required."
[[ -f README.md && -f src/scanner.py && -f .github/workflows/revenue-repository-scan.yml ]] || fail "Run from the GRRI project root."
gh auth status >/dev/null 2>&1 || fail "No authenticated GitHub CLI session."
ACTOR="$(gh api user --jq .login)"
[[ "$ACTOR" == "$OWNER" ]] || fail "Authenticated as '$ACTOR', expected '$OWNER'."
[[ ! -d .git ]] || fail "Local .git already exists. Use a fresh extracted project folder; history will not be overwritten."

EXISTING="false"
if gh api "repos/${FULL_NAME}" >/dev/null 2>&1; then
  EXISTING="true"
  META="$(gh api "repos/${FULL_NAME}")"
  python3 - "$META" <<'PYMETA'
import json,sys
x=json.loads(sys.argv[1])
assert x['owner']['login']=='manish91082-coder' and x['name']=='revenue-repository-intelligence', 'Target identity mismatch'
assert x['private'] is False, 'Target must be public'
assert x['archived'] is False and x['fork'] is False, 'Target must be active and not a fork'
assert x['default_branch']=='main', 'Expected default branch main'
PYMETA
  TREE="$(gh api "repos/${FULL_NAME}/git/trees/main?recursive=1")"
  python3 - "$TREE" <<'PYTREE'
import json,sys
x=json.loads(sys.argv[1])
paths=sorted(i['path'] for i in x.get('tree',[]) if i.get('type')=='blob')
if paths != ['README.md']:
    raise SystemExit(f'Refusing to overwrite non-starter repository tree: {paths[:25]}')
PYTREE
fi

gh auth setup-git >/dev/null 2>&1 || fail "Could not configure GitHub CLI authentication for Git."
if [[ "$EXISTING" == "true" ]]; then
  git init --initial-branch=main
  git remote add origin "$REMOTE_URL"
  git fetch origin main
  # Keep the owner-created initial commit as the parent; never force-push.
  git reset --soft FETCH_HEAD
  git add -A
  git diff --cached --quiet && fail "No project files to publish."
  git -c user.name="${GIT_AUTHOR_NAME:-GRRI Bootstrap}" \
      -c user.email="${GIT_AUTHOR_EMAIL:-grri-bootstrap@users.noreply.github.com}" \
      commit -m "feat: publish GRRI scanner, evidence catalog and recurring workflow"
  git push --set-upstream origin main
else
  gh repo create "$FULL_NAME" --public --source=. --remote=origin --push --description "$DESCRIPTION"
fi

IS_PRIVATE="$(gh api "repos/${FULL_NAME}" --jq .private)"
[[ "$IS_PRIVATE" == "false" ]] || fail "Repository is not public after publish."
DEFAULT_BRANCH="$(gh api "repos/${FULL_NAME}" --jq .default_branch)"
COMMIT_SHA="$(git rev-parse HEAD)"
printf '\nRepository source published successfully.\nURL: https://github.com/%s\nVisibility: public\nDefault branch: %s\nCommit: %s\n' "$FULL_NAME" "$DEFAULT_BRANCH" "$COMMIT_SHA"
printf 'Next: inspect Actions and confirm the first Revenue Repository Intelligence Scan run.\n'
