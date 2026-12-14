#!/usr/bin/env bash
#
# Commits the fresh report + ping timestamp.
# Report commits honor REPORT_FREQUENCY from settings.txt
# (every-run | daily | weekly). The .last-ping timestamp ALWAYS commits
# when a ping ran — the next tick needs it to compute cadence.
# Outages always commit immediately.
#
# Env: DOWN (down count, default 0), PINGED (true when a ping ran).
set -uo pipefail

FREQ="$(grep -E '^REPORT_FREQUENCY=' settings.txt 2>/dev/null | cut -d= -f2 | tr '[:upper:]' '[:lower:]' | tr -d '[:space:]')"
[ -z "$FREQ" ] && FREQ=every-run
DOWN="${DOWN:-0}"
PINGED="${PINGED:-false}"

should=false
case "$FREQ" in
  every-run | "")
    should=true
    ;;
  daily | weekly)
    if [ "$DOWN" -gt 0 ]; then
      echo "Outage detected — committing regardless of rhythm."
      should=true
    else
      LAST_EPOCH=$(git log -1 --format=%ct -- uptime.svg 2>/dev/null || echo 0)
      NOW=$(date +%s)
      AGE_DAYS=$(((NOW - LAST_EPOCH) / 86400))
      if [ "$FREQ" = "daily" ]; then
        [ "$AGE_DAYS" -ge 1 ] && should=true
      else
        [ "$AGE_DAYS" -ge 7 ] && should=true
      fi
      echo "Last report commit $AGE_DAYS day(s) ago (rhythm: $FREQ)."
    fi
    ;;
  *)
    echo "::warning::Unknown report frequency '$FREQ' — committing."
    should=true
    ;;
esac

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

if [ "$should" = true ]; then
  git add uptime.svg README.md history.ndjson
  [ "$PINGED" = true ] && git add .last-ping
  if git diff --quiet --cached; then
    echo "Nothing to commit."
  else
    git commit -m "docs: uptime report [skip ci]" && git push && echo "Report committed."
  fi
elif [ "$PINGED" = true ]; then
  git add .last-ping history.ndjson
  if git diff --quiet --cached; then
    echo "Nothing to commit."
  else
    git commit -m "chore: record ping timestamp [skip ci]" && git push && echo "Timestamp recorded."
  fi
else
  echo "Rhythm is '$FREQ' and nothing urgent — skipping commit."
fi
