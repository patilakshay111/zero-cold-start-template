Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.
Put one URL per line in `urls.txt` (`#` = comment). Any public `https://` URL works. After committing a new URL, wait about a minute for the check to finish, then refresh.

Settings (`settings.txt` + commit)
`CADENCE_MINUTES=5` — ping every 5 min (or 10/15/30/60)
`ALERT_ON_DOWN=true` — email on downtime
## Live report

![Uptime report](./uptime.svg?v=2)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | 30-day | Streak | Result |
| --- | --- | --- | --- | --- | --- |
| https://example.com | `200` | 31ms | 100.0% | 3 | **UP** |

*Updated 2026-12-14 22:47 UTC · 1/1 up · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*
<!-- ZERO-COLD-START-REPORT:END -->

[Full history →](./REPORT.md)
