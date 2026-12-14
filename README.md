# My Uptime Monitor

[![keep-alive](https://github.com/OWNER/REPO/actions/workflows/ping.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/ping.yml)
[![heartbeat](https://github.com/OWNER/REPO/actions/workflows/keep-schedule-alive.yml/badge.svg)](https://github.com/OWNER/REPO/actions/workflows/keep-schedule-alive.yml)

Keeps my services awake — pings every URL in `urls.txt` on my schedule and
writes the results right here. Powered by
[ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). Costs $0 forever.

## 60-second setup (do this once)

1. Click **Use this template** (green button on the template repo) → **Create repository**.
   Choose **Private** (recommended — your URLs and stats stay visible only to
   you) or Public if you want to show off your uptime.
2. In your new repo: **Actions** → **setup** → **Run workflow** → paste your URLs
   (one per line), pick a cadence → **Run workflow**.
3. Done. Go to **Actions → keep-alive → Run workflow** for an instant first
   check, or wait for the schedule.

## Managing URLs

- **Easy way:** re-run the **setup** workflow anytime with your new full list —
  it rewrites `urls.txt` for you.
- **Manual way:** edit `urls.txt` directly (one URL per line, `#` for comments,
  blank lines ignored) and commit.
- Any public `https://` URL works: Render, Railway, Fly.io, Koyeb, Vercel…
- Tip: root or `/health` endpoints are ideal — each ping downloads ~1 KB.

## Privacy: yours alone by default

- **Visibility:** keep the repo **Private** unless you want people looking at
  your stats — private hides your URLs, history, and reports from everyone but
  you. Go Public only to show off uptime.
- **Editing:** only you (the owner) — and anyone *you* explicitly add under
  Settings → Collaborators — can edit `urls.txt`, change the schedule, or touch
  workflows. Add nobody, and nobody else can change anything.
- **No tokens to leak:** the workflows authenticate with GitHub's automatic
  `GITHUB_TOKEN`. There are no personal access tokens or secrets to manage.

## Ping cadence

| Every | Cron | Good for |
| --- | --- | --- |
| 5 min | `*/5 * * * *` | Free-tier wakefulness (default) |
| 10 min | `*/10 * * * *` | Light monitoring |
| 15 min | `*/15 * * * *` | Low-traffic services |
| 30 min | `*/30 * * * *` | Hobby projects |
| 60 min | `0 * * * *` | Bare-minimum heartbeat |

Change it without touching YAML: re-run **setup** and pick a cadence.
(Or edit the `cron:` line in `.github/workflows/ping.yml` directly.)
Note: GitHub schedules can slip a few minutes under heavy load — normal on free accounts.

## Alerts (downtime emails)

`fail-on-error` is **on by default**: any down URL fails the run, and GitHub
automatically emails you. No extra setup.

**Slack** (add as a step after pinging, or re-run setup and add it):
```yaml
- name: Notify Slack
  if: steps.ping.outputs.all-up != 'true'
  run: curl -X POST -H 'Content-type: application/json' --data '{"text":"Uptime alert: ${{ steps.ping.outputs.down }} URL(s) down"}' ${{ secrets.SLACK_WEBHOOK }}
```
**Discord:** same idea with `{"content": "..."}` to `${{ secrets.DISCORD_WEBHOOK }}`.

## Live report

Updated automatically after every run — table below plus the card image.
**New/changed URLs are validated instantly:** any commit to `urls.txt`
triggers an immediate ping run, so you find out right away if a URL is
actually pingable instead of waiting for the schedule.

**Report rhythm** (set in setup, re-runnable anytime): pings always run on
your cadence — this only controls how often the README history is committed:

| Rhythm | Commits the report… |
| --- | --- |
| `every-run` | Every run (live pulse, default) |
| `daily` | At most once a day |
| `weekly` | At most once a week |

Outages always commit immediately regardless of rhythm — bad news never waits.

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
*No runs yet — run the **keep-alive** workflow once to generate the first report.*
<!-- ZERO-COLD-START-REPORT:END -->

Per-run details (per-URL status, latency) also appear in each run's
**Job Summary** under the Actions tab.

## Heartbeat (never gets auto-disabled)

GitHub switches off scheduled workflows in repos quiet for 60 days.
`keep-schedule-alive` checks every Sunday and pushes an empty commit only if
nothing landed for 45+ days. You never think about it again.

## Troubleshooting

| Symptom | Fix |
| --- | --- |
| Report not updating | Open the latest **keep-alive** run — red steps explain why; re-run it |
| `fail-on-error` emails too noisy | Re-run **setup** with `fail_on_error: false`, keep watching the report |
| Want faster/slower pings | Re-run **setup**, pick a new cadence |
| Badges show 404 | Re-run **setup** once — it writes your real `owner/repo` into badge URLs |

## FAQ

- **Does this keep Render's free tier awake?** Yes — regular HTTP traffic is exactly what prevents sleeping.
- **Cost?** $0: GitHub Actions free tier + no external services.
- **How many URLs?** Unlimited — one run pings them all in parallel.
- **Private or public?** Private recommended — see Privacy above. Public works identically, except your stats become visible to everyone.

## Powered by

[ZeroColdStart](https://github.com/patilakshay111/zero-cold-start) — the ping engine.
Star it if this keeps your apps awake.

## License

**Non-commercial.** Free for personal, hobby, research, education, and
nonprofit use under the [PolyForm Noncommercial 1.0.0](./LICENSE) license.
Commercial use requires written permission — contact asp7276@gmail.com.
