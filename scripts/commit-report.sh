#!/usr/bin/env bash
#
# Commit the fresh uptime report according to the configured rhythm.
# Pings always run on schedule (wakefulness untouched) — this only gates
# the noisy README/uptime.svg commits.
#
# Env:
#   REPORT_FREQUENCY  every-run (default) | daily | weekly
#   DOWN              number of down URLs in this run (outages always commit)
#
# Rhythm source: the .zero-cold-start config file written by the setup
# workflow. Missing file/unknown value = commit (safe default).
set -uo pipefail

FREQ="${REPORT_FREQUENCY:-every-run}"
DOWN="${DOWN:-0}"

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

if [ "$should" = true ]; then
  git config user.name "github-actions[bot]"
  git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
  git add uptime.svg README.md
  if git diff --quiet --cached; then
    echo "Report unchanged — nothing to commit."
  else
    git commit -m "docs: uptime report [skip ci]" && git push && echo "Report committed."
  fi
else
  echo "Rhythm is '$FREQ' and nothing urgent — skipping commit."
fi
