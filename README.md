Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

Put one URL per line in `urls.txt` (`#` = comment). Any public `https://` URL works.

## Settings (`settings.txt` + commit)

- `CADENCE_MINUTES=5` — ping every 5 min (or 10/15/30/60)
- `ALERT_ON_DOWN=true` — email on downtime

## Live report

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
| URL | Status | Latency | 30-day | Streak | Result |
| --- | --- | --- | --- | --- | --- |
| https://example.com | `200` | 42ms | 100.0% | 2 | **UP** |

*Updated 2026-12-14 22:36 UTC · 1/1 up · checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*
<!-- ZERO-COLD-START-REPORT:END -->

[Full history →](./REPORT.md)
