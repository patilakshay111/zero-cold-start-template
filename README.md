Pings every URL in `urls.txt` on a schedule and writes the results below. Powered by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start). $0 forever.

Edit `urls.txt` — one URL per line, `#` for comments, blank lines ignored — and commit. Or re-run **setup** with your new list. Any public `https://` URL works (Render, Railway, Fly.io…); root or `/health` endpoints are ideal.

**Settings (re-run setup to change; defaults are fine — leave as is)**
- **Cadence:** every 5 / 10 / 15 / 30 / 60 min (default: 5) → `cron:` line in `.github/workflows/ping.yml`
- **Report rhythm:** every-run / daily / weekly (default: every-run; outages always reported) → `REPORT_FREQUENCY` in `.zero-cold-start`
- **Downtime emails:** on by default (`fail-on-error` in `ping.yml`) — GitHub emails you when something's down

## Live report

![Uptime report](./uptime.svg)

<!-- ZERO-COLD-START-REPORT:START -->
*No runs yet — run the **keep-alive** workflow once to generate the first report.*
<!-- ZERO-COLD-START:END -->
