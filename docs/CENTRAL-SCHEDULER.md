# Central scheduler (recommended)

Pings are driven by the **ZeroColdStart coordinator**: one external cron hits
one authenticated endpoint every 5 minutes, and the coordinator dispatches
`coordinator-ping.yml` in every opted-in repo via a GitHub App installation
token. No per-repo cron, no user tokens, no duplicate pings.

## Setup (2 minutes, once per user)

1. Click **Install ZeroColdStart** in the README (or open
   `https://github.com/apps/<app-slug>/installations/new`).
2. GitHub shows its own App installation confirmation — approve it. This
   consent screen cannot be skipped or automated; that is GitHub protecting
   your account, and the coordinator never sees your password or tokens.
3. Choose **Only select repositories** → pick your monitor repo(s). Choose
   **All repositories** only if you want future clones auto-enrolled; otherwise
   you must add each new clone under the App's installation settings (GitHub
   limitation — an App can't see repos you didn't grant). App access is
   read-only: repo contents (only `.zero-cold-start.json`), workflow dispatch,
   metadata — it never writes your files.
4. Use this template → paste URLs into `urls.txt` → done.

## How it works

- The coordinator lists installation repositories fresh on every tick, so a
  new clone (which ships `.zero-cold-start.json`) is enrolled automatically
  when the App has all-repository access.
- Repos without the marker file are ignored — fork the template, delete the
  marker, and the coordinator will never touch your repo.
- Your repo's `coordinator-ping.yml` reads `urls.txt`/`settings.txt` locally,
  checks `.last-ping` against `CADENCE_MINUTES`, and pings only when due.
  A 10-minute repo is pinged every second tick; a 5-minute repo every tick.
- Reports, downtime emails (`ALERT_ON_DOWN`), and commit behavior are
  unchanged. The ping itself still runs inside your repo via
  `patilakshay111/zero-cold-start@v1`; the coordinator only says *when*.

## Permissions the App needs (exact)

| Permission | Access | Why |
| --- | --- | --- |
| Actions | Read and write | Dispatch `coordinator-ping.yml` (`workflow_dispatch`). `repository_dispatch` is deliberately not used — it would need broader Contents: write. |
| Contents | Read-only | Read `.zero-cold-start.json` to enforce opt-in. The coordinator never commits; your workflow commits with its own `GITHUB_TOKEN`. |
| Metadata | Read-only | Mandatory for every GitHub App. |

## Fallback: self-scheduling (documented, opt-in only)

`ping.yml` ships **without** a `schedule` trigger so it can never double-ping
alongside the coordinator. If you uninstall the App and want a fully
self-contained repo, re-add this block to `ping.yml`:

```yaml
on:
  schedule:
    - cron: "*/5 * * * *"
```

Note the trade-off you are accepting: GitHub's schedule runs on shared
best-effort infrastructure (delays of 5–20 min at crowded boundaries, silently
dropped runs, auto-disable after 60 days of inactivity). That is exactly what
the coordinator exists to avoid.

## Troubleshooting

| Symptom | Cause → fix |
| --- | --- |
| No `coordinator-ping` runs | App not installed, or installed with "only select repositories" and this repo not added → check App installation settings. |
| Runs exist but always skip | `.last-ping` newer than cadence (normal), or `CADENCE_MINUTES` malformed (falls back to 5 with a warning). |
| `force` a ping now | Actions → coordinator-ping → Run workflow → set `force: true`. |
| Removed the marker | Coordinator skips the repo from the next tick on. Re-add `.zero-cold-start.json` to re-enroll. |
