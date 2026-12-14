Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

[![keep-alive](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/ping.yml/badge.svg)](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/ping.yml)

Put one URL per line in `urls.txt` (`#` = comment). Any public `https://` URL works. After committing a new URL, wait 10-30 secs for the check to finish, then refresh.

Settings (`settings.txt` + commit)
`CADENCE_MINUTES=5` — ping every 5 min (or 10/15/30/60)
`ALERT_ON_DOWN=true` — email on downtime

Backup ticker (optional): point cron-job.org at `POST .../actions/workflows/ping.yml/dispatches` (`Authorization: Bearer <fine-grained PAT with Actions read+write>`, body `{"ref":"main"}`) as an external watchdog if GitHub scheduling ever stalls.
## Live report

![Uptime report](./uptime.svg?v=2)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | 30-day | Streak | Result |
| --- | --- | --- | --- | --- | --- |
| https://example.com | `200` | 42ms | 100.0% | 4 | **UP** |

*Updated 2026-12-14 23:29 UTC · 1/1 up · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*
<!-- ZERO-COLD-START-REPORT:END -->

[Full history →](./REPORT.md)
