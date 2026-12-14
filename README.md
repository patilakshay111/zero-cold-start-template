# My Uptime Monitor

[![keep-alive](https://github.com/OWNER/REPO/actions/workflows/ping.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ping.yml)
[![heartbeat](https://github.com/OWNER/REPO/actions/workflows/keep-schedule-alive.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/keep-schedule-alive.yml)

Pings every URL in `urls.txt` on a schedule and writes the results below.
Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

## Setup (once)

1. Click **Use this template** → **Create repository** (choose **Private** to keep your stats to yourself).
2. **Actions** → **setup** → **Run workflow** → paste your URLs, pick a cadence → Run.
3. Done. Run **keep-alive** manually for an instant first check, or wait for the schedule.

## Managing URLs

Edit `urls.txt` — one URL per line, `#` for comments, blank lines ignored —
and commit. Or re-run **setup** with your new list. Any public `https://`
URL works (Render, Railway, Fly.io…); root or `/health` endpoints are ideal.

## Settings (re-run setup to change)

- **Cadence:** every 5 / 10 / 15 / 30 / 60 min (default: 5)
- **Report rhythm:** every-run / daily / weekly (default: every-run; outages always reported immediately)
- **Downtime emails:** on by default — GitHub emails you when something's down

## Live report

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
*No runs yet — run the **keep-alive** workflow once to generate the first report.*
<!-- ZERO-COLD-START-REPORT:END -->

---
*Private repo = stats visible only to you. Non-commercial use only — see [LICENSE](./LICENSE).*
