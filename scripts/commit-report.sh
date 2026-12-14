#!/usr/bin/env bash
# Commits the fresh report to the uptime-reports side branch (main stays
# pristine) and fixes the main README's report links once (first run).
# Outages always commit immediately. Stdlib git only.
set -uo pipefail

PINGED="${PINGED:-false}"
BRANCH=uptime-reports

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

if [ "$PINGED" != true ]; then
  echo "Nothing pinged — nothing to commit."
  exit 0
fi

MAIN_DIR=$(git rev-parse --show-toplevel)
WORK=/tmp/zcs-reports
git worktree prune >/dev/null 2>&1 || true
git worktree remove --force "$WORK" >/dev/null 2>&1 || true
rm -rf "$WORK"

if git ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  git fetch origin "$BRANCH:$BRANCH" >/dev/null 2>&1 || true
  git worktree add "$WORK" "$BRANCH"
else
  git worktree add --detach "$WORK"
  (cd "$WORK" && git checkout --orphan "$BRANCH" && git rm -rf . >/dev/null 2>&1 || true)
fi

cp "$MAIN_DIR/uptime.svg" "$MAIN_DIR/history.ndjson" "$MAIN_DIR/.last-ping" "$MAIN_DIR/REPORT.md" "$WORK"/
cd "$WORK"
git add uptime.svg history.ndjson .last-ping REPORT.md
if git diff --quiet --cached; then
  echo "Reports unchanged."
else
  git commit -m "docs: uptime report [skip ci]"
  git pull --rebase origin "$BRANCH" >/dev/null 2>&1 || true
  git push -u origin "$BRANCH" && echo "Report pushed to $BRANCH."
fi
cd "$MAIN_DIR"
git worktree remove --force "$WORK"
git worktree prune

# One-time fix: point the main README at this repo's report URLs.
git add README.md
if git diff --quiet --cached; then
  echo "README unchanged."
else
  git commit -m "chore: fix report links [skip ci]"
  git pull --rebase || true
  git push && echo "README links fixed."
fi
