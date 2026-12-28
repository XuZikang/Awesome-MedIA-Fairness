#!/usr/bin/env bash
# Weekly discovery publishes Chinese review packets only; README additions require human approval.
set -euo pipefail
REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"
mkdir -p .local
exec 9>.local/weekly.lock
python3 -c 'import fcntl; fcntl.flock(9, fcntl.LOCK_EX | fcntl.LOCK_NB)' || { echo "Another literature update is running"; exit 1; }
test -z "$(git status --porcelain --untracked-files=no)"
python3 -m unittest discover -s tests -q
python3 scripts/validate_catalog.py
python3 -m scripts.recall > .local/recall-preflight.json

git fetch origin refs/heads/main:refs/remotes/origin/main
# The service updates source code before opening this shell script.
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)"
PUBLICATION_TREE="$(mktemp -d "$REPO_ROOT/.local/publication.XXXXXX")"
rmdir "$PUBLICATION_TREE"
# Retry an already validated weekly commit before advancing another interval.
if [[ -f .local/unpublished-weekly ]]; then
  read -r previous < .local/unpublished-weekly
  [[ "$previous" =~ ^[0-9a-f]{40}$ ]]
  if ! git merge-base --is-ancestor "$previous" origin/main; then
    git merge-base --is-ancestor origin/main "$previous" || {
      echo "Unpublished weekly update diverged. Reconcile $previous before continuing." >&2
      exit 1
    }
    git -c 'credential.helper=!gh auth git-credential' push origin "$previous":refs/heads/main
    git merge --ff-only "$previous"
  fi
  rm -f .local/unpublished-weekly
fi
git worktree prune --expire now
git worktree add --detach "$PUBLICATION_TREE" origin/main
rm -f "$PUBLICATION_TREE/reports/run-status.json"
set +e
python3 -u -m scripts.literature_pipeline.cli --require-model \
  --catalog "$PUBLICATION_TREE/README.md" \
  --state "$PUBLICATION_TREE/data/literature-state.json" \
  --output "$PUBLICATION_TREE/reports"
PIPELINE_STATUS=$?
set -e
# No stale marker can authorize publication after a fatal error.
test -f "$PUBLICATION_TREE/reports/run-status.json"
if [[ "$PIPELINE_STATUS" != 0 && "$PIPELINE_STATUS" != 2 ]]; then
  exit "$PIPELINE_STATUS"
fi
export LITERATURE_PDF_DIR="${LITERATURE_PDF_DIR:-$REPO_ROOT/.local/pdfs}"
python3 -m scripts.approved_queue --root "$PUBLICATION_TREE"
python3 -m scripts.promotions --root "$PUBLICATION_TREE"
python3 - "$PUBLICATION_TREE" <<'PY'
import json,sys
from pathlib import Path
from scripts.validate_catalog import CatalogValidator,IssueFormValidator
root=Path(sys.argv[1]);text=(root/'README.md').read_text()
errors=CatalogValidator(text).validate()+IssueFormValidator(text,(root/'.github/ISSUE_TEMPLATE/01-paper-suggestion.yml').read_text()).validate()
if errors:raise SystemExit('\n'.join(errors))
status=json.loads((root/'reports/run-status.json').read_text())
if not (root/'reports/review-latest.md').exists():raise SystemExit('Review packet missing')
queue = json.loads((root/'data/approved-pending.json').read_text())
if len(queue) != status['human_review']['approved_waiting']:
    raise SystemExit('Approved count mismatch')
PY
git -C "$PUBLICATION_TREE" config user.name "Medical Fairness Literature Bot"
git -C "$PUBLICATION_TREE" config user.email "medical-fairness-literature@users.noreply.github.com"
test -z "$(git -C "$PUBLICATION_TREE" diff -- README.md data/catalog.json assets/badges)"
git -C "$PUBLICATION_TREE" add data/literature-state.json data/approved-pending.json reports
if ! git -C "$PUBLICATION_TREE" diff --cached --quiet; then
  git -C "$PUBLICATION_TREE" diff --cached --check
  git -C "$PUBLICATION_TREE" commit -m "docs: update literature candidates for human review"
fi
git -C "$PUBLICATION_TREE" rev-parse HEAD > .local/unpublished-weekly
git -C "$PUBLICATION_TREE" -c 'credential.helper=!gh auth git-credential' push origin HEAD:refs/heads/main
rm -f .local/unpublished-weekly
# Remove only this clean, successfully published transient worktree.
git worktree remove "$PUBLICATION_TREE"
exit "$PIPELINE_STATUS"
