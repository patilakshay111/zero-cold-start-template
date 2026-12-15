Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

[![Install ZeroColdStart](https://img.shields.io/badge/Install-ZeroColdStart_scheduler-16A34A?style=for-the-badge&logo=github&logoColor=white)](https://github.com/apps/zero-cold-start-scheduler/installations/new)
<br />**New here? Click Install**, approve GitHub's confirmation, choose **All repositories** so future clones enroll automatically — then use this template and paste URLs. No tokens, no YAML. ([How it works](./docs/CENTRAL-SCHEDULER.md))

[![coordinator-ping](https://github.com/OWNER/REPO/actions/workflows/coordinator-ping.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/coordinator-ping.yml)

<details>
<summary><b>Setup & settings</b> (click to expand)</summary>

### 1. Add your URLs

Open `urls.txt`, delete the example line, and put one URL per line. Lines
starting with `#` are comments and blank lines are ignored. Any public
`https://` URL works — a root domain or a lightweight `/health` endpoint is
ideal (each ping downloads ~1 KB). Commit the file: an instant validation
run fires within seconds and the Live report below fills in, proving your
setup works. To add or remove a service later, just edit `urls.txt` again.

### 2. Settings reference (`settings.txt` + commit)

| Setting | Values | Default | Meaning |
| --- | --- | --- | --- |
| `CADENCE_MINUTES` | `5` `10` `15` `30` `60` | `5` | How often your URLs get pinged. The coordinator ticks every 5 min and your repo pings only when due — so `10` means every second tick, `30` every sixth. Anything else falls back to `5`. |
| `ALERT_ON_DOWN` | `true` `false` | `true` | `true`: any down URL fails the run and GitHub emails you. `false`: runs stay green, downtime shows only in the report. |

### 3. How timing works

You never configure a cron. One external ticker calls the central
coordinator every 5 minutes; the coordinator dispatches this repo's
`coordinator-ping.yml` workflow via the GitHub App you installed. The
workflow compares the current time against `.last-ping` using your
`CADENCE_MINUTES` and skips quietly when nothing is due — a skipped tick
costs no pings and commits nothing. A fresh repo (no `.last-ping` yet)
pings immediately on its first dispatch.

### 4. Reports & alerts

Every due run commits an updated status card (`uptime.svg`), the table in
this README, a full log (`history.ndjson`, 90 days), and `REPORT.md` —
all on `main`, no branches. The **Live report** section below this dropdown
always shows the latest result. With `ALERT_ON_DOWN=true`, GitHub emails
you whenever a scheduled run fails.

### 5. Do I need anything else?

No. No YAML editing, no tokens, no secrets, no cron-job.org of your own —
the Install button above covers all timing permanently. (`ping.yml` remains
as a documented self-scheduling fallback; it has no local cron by default
so the two paths can never double-ping. Details in
[CENTRAL-SCHEDULER.md](./docs/CENTRAL-SCHEDULER.md).)

### 6. Quick troubleshooting

- **No runs appearing**: the App isn't installed on this repo, or it was
  installed with "only select repositories" and this repo wasn't added —
  check the App's installation settings.
- **Runs exist but always skip**: normal when the last ping is newer than
  your cadence; or `CADENCE_MINUTES` is malformed (falls back to `5`).
- **Ping a service right now**: Actions → coordinator-ping → Run workflow →
  set `force: true`.
- **Stop central pings**: delete `.zero-cold-start.json` — the coordinator
  skips the repo from the next tick on.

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
