Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

## Setup (once)

1. Click **Use this template** → **Create repository** (choose **Private** to keep your stats to yourself).
2. Open `urls.txt` → pencil icon → paste your URLs (one per line) → **Commit changes**. An instant check run validates them right away.
3. Done. Tweak `settings.txt` only if you want non-defaults.

## Managing URLs

Edit `urls.txt` — one URL per line, `#` for comments, blank lines ignored — and commit. Any public `https://` URL works (Render, Railway, Fly.io…); root or `/health` endpoints are ideal.

## Settings (edit `settings.txt` + commit; defaults are fine)

- **Cadence:** every 5 / 10 / 15 / 30 / 60 min (default: 5) → `CADENCE_MINUTES=`
- **Report rhythm:** every-run / daily / weekly (default: every-run; outages always reported) → `REPORT_FREQUENCY=`
- **Downtime emails:** on by default → `ALERT_ON_DOWN=true` — GitHub emails you when something's down

## Live report

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
*No runs yet — run the **keep-alive** workflow once to generate the first report.*
<!-- ZERO-COLD-START:END -->
