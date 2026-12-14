#!/usr/bin/env python3
"""Generate uptime.svg + REPORT.md from the ping results, and point the
main README at this repo's report URLs.

Reads RESULTS_JSON env var: [{"url","ok","status","ms"}, ...].
Maintains history.ndjson (one JSON line per URL per run, pruned to 90 days)
and renders a metrics-style status card: per-URL rows with status dot,
latency, 30-day uptime %, current streak, and a latency sparkline.
Writes REPORT.md (table + card embed, lives on the uptime-reports branch)
and replaces any OWNER/REPO placeholders in README.md with this repo's
actual slug (one-time fix from the git remote). Stdlib only.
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
SPARK_POINTS = 24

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
    lat = [e["ms"] for e in pts if isinstance(e.get("ms"), (int, float))][-SPARK_POINTS:]
    return ups, total, pct, streak, lat


def sparkline(values: list, x0: int, y0: int, w: int, h: int, color: str) -> str:
    if len(values) < 2:
        return ""
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    n = len(values)
    pts = []
    for i, v in enumerate(values):
        x = x0 + (i / (n - 1)) * w
        y = y0 + h - ((v - lo) / span) * h
        pts.append(f"{x:.1f},{y:.1f}")
    return (
        f'<polyline points="{" ".join(pts)}" fill="none" '
        f'stroke="{color}" stroke-width="1.5" stroke-linecap="round"/>'
    )


rows_svg = []
rows_md = []
total_ups = 0
H = PAD_TOP + len(results) * ROW_H + PAD_BOTTOM

for i, r in enumerate(results):
    url = str(r.get("url", "?"))
    ok = bool(r.get("ok"))
    code = r.get("status", "?")
    ms = r.get("ms", "?")
    ups, total, pct, streak, lat = stats_for(url)
    total_ups += 1 if ok else 0
    color = GREEN if ok else RED
    label = "UP" if ok else "DOWN"
    pct_txt = f"{pct:.1f}%" if pct is not None else "—"
    y = PAD_TOP + i * ROW_H
    rows_svg.append(
        f'<circle cx="28" cy="{y + 30}" r="7" fill="{color}"/>'
        f'<text x="46" y="{y + 26}" font-size="15" fill="#F8FAFC" '
        f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
        f"{escape(short(host_of(url)))}</text>"
        f'<text x="46" y="{y + 46}" font-size="12" fill="{MUTED}" '
        f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace">'
        f"{escape(str(code))} · {escape(str(ms))}ms · {pct_txt} (30d) · "
        f"streak {streak} · {label}</text>"
        f"{sparkline(lat, W - 180, y + 14, 156, 32, color)}"
    )
    rows_md.append(
        f"| {url} | `{code}` | {ms}ms | "
        f"{pct_txt if pct is not None else '—'} | {streak} | **{label}** |"
    )

table = (
    "| URL | Status | Latency | 30-day | Streak | Result |\n"
    "| --- | --- | --- | --- | --- | --- |\n" + "\n".join(rows_md)
)
report_md = (
    "# Uptime report\n\n"
    f"*Updated {now_label} · {total_ups}/{len(results)} up · "
    "checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*\n\n"
    "![Uptime](./uptime.svg)\n\n" + table + "\n"
)
with open("REPORT.md", "w", encoding="utf-8") as f:
    f.write(report_md)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img">'
    f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>'
    f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="15" fill="none" '
    f'stroke="{BORDER}" stroke-width="1"/>'
    f'<text x="24" y="32" font-size="19" font-weight="700" fill="#F8FAFC" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f"ZeroColdStart Uptime</text>"
    f'<text x="24" y="52" font-size="12" fill="{MUTED}" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f"{escape(now_label)} · {total_ups}/{len(results)} up</text>"
    f"{''.join(rows_svg)}</svg>"
)
with open("uptime.svg", "w", encoding="utf-8") as f:
    f.write(svg)


def fix_readme_links() -> None:
    """Point the README's report embeds at this repo.

    Rewrites ANY owner/repo in the two report URLs (placeholders, the
    template's own slug inherited by generated repos, or stale values)
    to the current repo's slug from the git remote. No-op when already
    correct, so normal runs never touch the README for this.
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
    new_content, n1 = re.subn(
        r"(https://raw\.githubusercontent\.com/)[^/\s)]+/[^/\s)]+"
        r"(/uptime-reports/uptime\.svg)",
        lambda mt: mt.group(1) + slug + mt.group(2),
        content,
    )
    new_content, n2 = re.subn(
        r"(https://github\.com/)[^/\s)]+/[^/\s)]+"
        r"(/blob/uptime-reports/REPORT\.md)",
        lambda mt: mt.group(1) + slug + mt.group(2),
        new_content,
    )
    if n1 + n2 == 0:
        return
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new_content)
    print(f"README report links pointed at {slug}.")


fix_readme_links()
print(f"REPORT.md + uptime.svg written ({len(results)} rows, history: {len(history)} points).")
