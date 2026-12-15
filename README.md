Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

[![Install ZeroColdStart](https://img.shields.io/badge/Install-ZeroColdStart_scheduler-16A34A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/apps/zero-cold-start-scheduler/installations/new)
<br />**New here? Click Install**, approve GitHub's confirmation, choose **All repositories** so future clones enroll automatically — then use this template and paste URLs. No tokens, no YAML. ([How it works](./docs/CENTRAL-SCHEDULER.md))

[![coordinator-ping](https://github.com/OWNER/REPO/actions/workflows/coordinator-ping.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/coordinator-ping.yml)

<details>
<summary><b>Setup & settings</b> (click to expand)</summary>

Put one URL per line in `urls.txt` (`#` = comment). Any public `https://` URL works. After committing a new URL, wait 10-30 secs for the check to finish, then refresh.

Settings (`settings.txt` + commit)
`CADENCE_MINUTES=5` — ping every 5 min (or 10/15/30/60)
`ALERT_ON_DOWN=true` — email on downtime

Timing: the [central coordinator](./docs/CENTRAL-SCHEDULER.md) dispatches `coordinator-ping.yml` every 5 min (install the App once — link above). `ping.yml` is the self-scheduling fallback (no local cron by default, so the two paths never double-ping).

</details>
## Live report

![Uptime report](./uptime.svg?v=2)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | 30-day | Streak | Result |
| --- | --- | --- | --- | --- | --- |
| https://example.com | `200` | 42ms | 100.0% | 4 | **UP** |

*Updated 2026-12-14 23:29 UTC · 1/1 up · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*
<!-- ZERO-COLD-START-REPORT:END -->

[Full history →](./REPORT.md)
