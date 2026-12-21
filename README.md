Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

[![Install ZeroColdStart](https://img.shields.io/badge/Install-ZeroColdStart_scheduler-16A34A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/apps/zero-cold-start-scheduler/installations/new)
<br />**New here? Click Install**, approve GitHub's confirmation, choose **Only select repositories** → pick your monitor repo (choose **All repositories** only if you want future clones auto-enrolled) — then use this template and paste URLs. No tokens, no YAML. App access is read-only: repo contents (only `.zero-cold-start.json`), workflow dispatch, metadata — it never writes your files. ([How it works](./docs/CENTRAL-SCHEDULER.md))

[![coordinator-ping](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/coordinator-ping.yml/badge.svg)](https://github.com/patilakshay111/zero-cold-start-template/actions/workflows/coordinator-ping.yml)

Put one URL per line in `urls.txt` (`#` = comment). Any public `https://` URL works. After committing a new URL, wait 10-30 secs for the check to finish, then refresh.

Settings (`settings.txt` + commit)
`CADENCE_MINUTES=5` — ping every 5 min (or 10/15/30/60)
`ALERT_ON_DOWN=true` — email on downtime

Timing: the [central coordinator](./docs/CENTRAL-SCHEDULER.md) dispatches `coordinator-ping.yml` every 5 min (install the App once — link above). `ping.yml` is the self-scheduling fallback (no local cron by default, so the two paths never double-ping).
## Live report

![Uptime report](./uptime.svg?v=2)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | 30-day | Coverage | Streak | Result |
| --- | --- | --- | --- | --- | --- | --- |
| https://example.com | `200` | 124ms | 100.0% | 85% | 1711 | **UP** |

*Updated 2026-12-21 21:31 UTC · 1/1 up · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start) · coverage 85.4% (1711/2004 expected checks)*
<!-- ZERO-COLD-START-REPORT:END -->

[Full history →](./REPORT.md)
