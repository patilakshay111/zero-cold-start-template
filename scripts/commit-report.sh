#!/usr/bin/env bash
# Commits the fresh report straight to main: uptime.svg, history.ndjson,
# .last-ping, REPORT.md and the README table. Skips only when nothing
# changed. Stdlib git only.
set -uo pipefail
PINGED="${PINGED:-false}"

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

if [ "$PINGED" != true ]; then
  echo "Nothing pinged — nothing to commit."
  exit 0
fi

git add uptime.svg history.ndjson .last-ping REPORT.md README.md
if git diff --quiet --cached; then
  echo "Report unchanged — nothing to commit."
else
  git commit -m "docs: uptime report [skip ci]"
  git pull --rebase >/dev/null 2>&1 || true
  git push && echo "Report committed."
fi
