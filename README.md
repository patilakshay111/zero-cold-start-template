# My Uptime Monitor

[![keep-alive](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/ping.yml/badge.svg)](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/ping.yml)
[![heartbeat](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/keep-schedule-alive.yml/badge.svg)](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/keep-schedule-alive.yml)

Keeps my services awake — pings every URL in `urls.txt` every 5 minutes.
Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start).

## Setup in 60 seconds

1. Click **Use this template** (green button on the template repo) → create your repo.
2. Go to **Actions** → **setup** → **Run workflow** → paste your URLs (one per line) → **Run**.
3. Done. Pings start on the 5-minute schedule; run **keep-alive** manually for an instant first check.

Edit `urls.txt` anytime (or re-run **setup**) to change URLs. Change the cron
line in `.github/workflows/ping.yml` to adjust cadence.

## Live report

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | Result |
| --- | --- | --- | --- |
| https://example.com | `200` | 34ms | **UP** |

*Updated 2026-12-14 20:42 UTC · 1 up / 0 down · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*
<!-- ZERO-COLD-START-REPORT:END -->
