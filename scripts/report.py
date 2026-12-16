#!/usr/bin/env python3
"""Generate uptime.svg + REPORT.md from the ping results and splice the
table into the main README. Everything lives on main — no side branches.

Reads RESULTS_JSON env var: [{"url","ok","status","ms"}, ...].
Maintains history.ndjson (one JSON line per URL per run, pruned to 90 days)
and renders a metrics-style status card: per-URL rows with status dot,
latency, 30-day uptime % and current streak.
Writes REPORT.md (table + card embed) and splices the same table into
README.md between the report markers. Stdlib only.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import time
from html import escape
from urllib.parse import urlparse

RESULTS_JSON = os.environ.get("RESULTS_JSON", "[]")
HISTORY_FILE = "history.ndjson"
HISTORY_DAYS = 90
START = "<!-- ZERO-COLD-START-REPORT:START -->"
END = "<!-- ZERO-COLD-START-REPORT:END -->"
BG, CARD, BORDER = "#0F172A", "#111827", "#334155"
GREEN, RED, MUTED = "#22C55E", "#DC2626", "#CBD5E1"
W, ROW_H, PAD_TOP, PAD_BOTTOM = 680, 68, 84, 20

try:
    results = json.loads(RESULTS_JSON)
except json.JSONDecodeError:
    print("RESULTS_JSON is not valid JSON — skipping report.", file=sys.stderr)
    sys.exit(0)

if not isinstance(results, list) or not results:
    print("No results — skipping report.")
    sys.exit(0)

now = int(time.time())
now_label = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

ALLOWED_CADENCE = (5, 10, 15, 30, 60)


def cadence_minutes() -> int:
    """Read CADENCE_MINUTES from settings.txt (same allowed list as workflows)."""
    try:
        with open("settings.txt", encoding="utf-8") as f:
            for line in f:
                m = re.match(r"^\s*CADENCE_MINUTES\s*=\s*(\d+)\s*$", line)
                if m:
                    n = int(m.group(1))
                    return n if n in ALLOWED_CADENCE else 5
    except OSError:
        pass
    return 5


cadence_min = cadence_minutes()
interval_sec = cadence_min * 60


def host_of(url: str) -> str:
    try:
        return urlparse(url).hostname or url
    except Exception:
        return url


def short(text: str, n: int = 46) -> str:
    return text if len(text) <= n else text[: n - 1] + "…"


def load_history() -> list:
    try:
        with open(HISTORY_FILE, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    except (OSError, ValueError):
        return []


def save_history(entries: list) -> None:
    cutoff = now - HISTORY_DAYS * 86400
    entries = [e for e in entries if isinstance(e, dict) and e.get("t", 0) >= cutoff]
    entries = entries[-5000:]
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        for e in entries:
            f.write(json.dumps(e) + "\n")


history = load_history()
for r in results:
    history.append(
        {
            "t": now,
            "url": str(r.get("url", "?")),
            "ok": bool(r.get("ok")),
            "status": r.get("status", "?"),
            "ms": r.get("ms"),
        }
    )
save_history(history)

WINDOW = 30 * 86400


def stats_for(url: str):
    pts = [e for e in history if e.get("url") == url and e.get("t", 0) >= now - WINDOW]
    if not pts:
        pts = [e for e in history if e.get("url") == url]
    total = len(pts)
    ups = sum(1 for e in pts if e.get("ok"))
    pct = (ups / total * 100) if total else None
    streak = 0
    for e in reversed(pts):
        if e.get("ok"):
            streak += 1
        else:
            break
    if not pts:
        return ups, total, pct, streak, None, 0, False
    first_t = min(int(e.get("t", 0)) for e in pts)
    last_t = max(int(e.get("t", 0)) for e in pts)
    window_start = max(now - WINDOW, first_t)
    expected = max(1, (now - window_start) // interval_sec + 1)
    coverage = min(100.0, total / expected * 100)
    stale = (now - last_t) > 2 * interval_sec
    return ups, total, pct, streak, coverage, expected, stale


rows_svg = []
rows_md = []
total_ups = 0
recorded_total = 0
expected_total = 0
any_stale = False
H = PAD_TOP + len(results) * ROW_H + PAD_BOTTOM

for i, r in enumerate(results):
    url = str(r.get("url", "?"))
    ok = bool(r.get("ok"))
    code = r.get("status", "?")
    ms = r.get("ms", "?")
    ups, total, pct, streak, coverage, expected, stale = stats_for(url)
    total_ups += 1 if ok else 0
    recorded_total += total
    expected_total += expected
    any_stale = any_stale or stale
    color = GREEN if ok else RED
    label = "UP" if ok else "DOWN"
    pct_txt = f"{pct:.1f}%" if pct is not None else "—"
    cov_txt = f"{coverage:.0f}%" if coverage is not None else "—"
    y = PAD_TOP + i * ROW_H
    rows_svg.append(
        f'<circle cx="28" cy="{y + 30}" r="7" fill="{color}"/>'
        f'<text x="46" y="{y + 26}" font-size="15" fill="#F8FAFC" '
        f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
        f"{escape(short(host_of(url)))}</text>"
        f'<text x="46" y="{y + 46}" font-size="12" fill="{MUTED}" '
        f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace">'
        f"{escape(str(code))} · {escape(str(ms))}ms · {pct_txt} (30d) · "
        f"cov {cov_txt} · streak {streak} · {label}</text>"
    )
    rows_md.append(
        f"| {url} | `{code}` | {ms}ms | "
        f"{pct_txt if pct is not None else '—'} | {cov_txt} | {streak} | **{label}** |"
    )

agg_cov = (
    min(100.0, recorded_total / expected_total * 100) if expected_total else None
)
cov_note = (
    f"coverage {agg_cov:.1f}% ({recorded_total}/{expected_total} expected checks)"
    if agg_cov is not None
    else "no checks recorded"
)
stale_note = " · STALE (last check older than 2× cadence)" if any_stale else ""

table = (
    "| URL | Status | Latency | 30-day | Coverage | Streak | Result |\n"
    "| --- | --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows_md)
)
block = (
    f"{table}\n\n*Updated {now_label} · {total_ups}/{len(results)} up · "
    f"checked every {cadence_min} min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start) · "
    f"{cov_note}{stale_note}*"
)

with open("REPORT.md", "w", encoding="utf-8") as f:
    f.write(
        "# Uptime report\n\n" + block + "\n\n![Uptime](./uptime.svg)\n"
    )

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img">'
    f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>'
    f'<rect x="1" y="1" width="{W - 2}" height="{H - 1}" rx="15" fill="none" '
    f'stroke="{BORDER}" stroke-width="1"/>'
    f'<text x="24" y="32" font-size="19" font-weight="700" fill="#F8FAFC" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f"ZeroColdStart Uptime</text>"
    f'<text x="24" y="52" font-size="12" fill="{MUTED}" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f"{escape(now_label)} · {total_ups}/{len(results)} up"
    + (f" · cov {agg_cov:.0f}%" if agg_cov is not None else "")
    + "</text>"
    f"{''.join(rows_svg)}</svg>"
)
with open("uptime.svg", "w", encoding="utf-8") as f:
    f.write(svg)

try:
    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
except OSError:
    readme = ""
if START in readme and END in readme:
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(f"{before}{START}\n{block}\n{END}{after}")
    print("README report table updated.")
else:
    print("Report markers missing in README — table left untouched.")

def fix_readme_links() -> None:
    """Point the README's generated links at this repo.

    Rewrites OWNER/REPO placeholders and any inherited wrong slug in the
    badge, card and history URLs to the current repo's slug from the git
    remote. No-op when already correct, so normal runs never touch the
    README for this.
    """
    try:
        with open("README.md", encoding="utf-8") as f:
            content = f.read()
    except OSError:
        return
    try:
        remote = subprocess.run(
            ["git", "config", "--get", "remote.origin.url"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
    except Exception:
        print("No git remote — leaving README links untouched.")
        return
    m = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?$", remote)
    if not m:
        return
    slug = f"{m.group(1)}/{m.group(2)}"
    new_content = content.replace("OWNER/REPO", slug)
    # Same shapes, but tolerant of intermediate path segments
    # (e.g. /uptime-reports/ between repo and file).
    shapes = [
        (r"https://raw\.githubusercontent\.com/", r"/uptime\.svg"),
        (r"https://github\.com/", r"/blob/uptime-reports/REPORT\.md"),
        (r"https://github\.com/", r"/actions/workflows/coordinator-ping\.yml"),
        (r"https://github\.com/", r"/actions/workflows/ping\.yml"),
    ]
    changed = "OWNER/REPO" in content
    for host, anchor in shapes:
        pat = (
            r"(" + host + r")[^/\s)]+/[^/\s)]+"
            r"((?:/[^/\s)]+)*" + anchor + r"[^)]*)"
        )
        new_content, n = re.subn(
            pat, lambda mt: mt.group(1) + slug + mt.group(2), new_content
        )
        if n:
            changed = True
    if not changed:
        return
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"README report links pointed at {slug}.")


fix_readme_links()
print(f"REPORT.md + uptime.svg written ({len(results)} rows, history: {len(history)} points).")
