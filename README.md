Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

## Setup (once)

1. Click **Use this template** → **Create repository** (choose **Private** to keep your stats to yourself).
2. Open `urls.txt` → pencil icon → paste your URLs (one per line) → **Commit changes**. An instant check run validates them right away.
3. Done. Tweak `settings.txt` only if you want non-defaults.

## Managing URLs

Edit `urls.txt` — one URL per line, `#` for comments, blank lines ignored — and commit. Any public `https://` URL works (Render, Railway, Fly.io…); root or `/health` endpoints are ideal.

## Settings (edit `settings.txt` + commit)

- **Cadence:** every 5 / 10 / 15 / 30 / 60 min (default: 5) → your repo: `settings.txt`, `CADENCE_MINUTES=`
- **Downtime emails:** on by default → your repo: `settings.txt`, `ALERT_ON_DOWN=true` — GitHub emails you when something's down

Reports live on the [`uptime-reports`](../../tree/uptime-reports) branch — `main` stays clean. Outages always commit immediately.

## Live report

![Uptime report](https://raw.githubusercontent.com/patilakshay111/zero-cold-start-template/uptime-reports/uptime.svg)

[Full history →](https://github.com/patilakshay111/zero-cold-start-template/blob/uptime-reports/REPORT.md)
