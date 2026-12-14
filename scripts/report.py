#!/usr/bin/env python3
"""Generate uptime.svg + README report block from the ping results.

Reads RESULTS_JSON env var: [{"url","ok","status","ms"}, ...].
Writes uptime.svg (dark status cards, one row per URL) and splices a
markdown table into README.md between the ZERO-COLD-START-REPORT markers.
Stdlib only.
"""
import datetime
import json
import os
import sys
from html import escape
from urllib.parse import urlparse

RESULTS_JSON = os.environ.get("RESULTS_JSON", "[]")
try:
    results = json.loads(RESULTS_JSON)
except json.JSONDecodeError:
    print("RESULTS_JSON is not valid JSON — skipping report.", file=sys.stderr)
    sys.exit(0)

if not isinstance(results, list) or not results:
    print("No results — skipping report.")
    sys.exit(0)

BG, CARD, BORDER = "#0F172A", "#111827", "#334155"
GREEN, RED, MUTED = "#22C55E", "#DC2626", "#CBD5E1"
W, ROW_H, PAD_TOP, PAD_BOTTOM = 680, 52, 76, 20
H = PAD_TOP + len(results) * ROW_H + PAD_BOTTOM
now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def host_of(url: str) -> str:
    try:
        return urlparse(url).hostname or url
    except Exception:
        return url


def short(text: str, n: int = 46) -> str:
    return text if len(text) <= n else text[: n - 1] + "…"


rows = []
for i, r in enumerate(results):
    url = str(r.get("url", "?"))
    ok = bool(r.get("ok"))
    code = r.get("status", "?")
    ms = r.get("ms", "?")
    color = GREEN if ok else RED
    label = "UP" if ok else "DOWN"
    y = PAD_TOP + i * ROW_H
    rows.append(
        f'<circle cx="28" cy="{y + 22}" r="7" fill="{color}"/>'
        f'<text x="46" y="{y + 28}" font-size="15" fill="#F8FAFC" '
        f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
        f"{escape(short(host_of(url)))}</text>"
        f'<text x="{W - 24}" y="{y + 28}" font-size="14" text-anchor="end" fill="{MUTED}" '
        f'font-family="ui-monospace,SFMono-Regular,Menlo,monospace">'
        f"{escape(str(code))} · {escape(str(ms))}ms · {label}</text>"
    )

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" role="img">'
    f'<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>'
    f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="15" fill="none" '
    f'stroke="{BORDER}" stroke-width="1"/>'
    f'<text x="24" y="34" font-size="19" font-weight="700" fill="#F8FAFC" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">'
    f"ZeroColdStart Uptime</text>"
    f'<text x="{W - 24}" y="32" font-size="12" text-anchor="end" fill="{MUTED}" '
    f'font-family="system-ui,-apple-system,Segoe UI,Roboto,sans-serif">{now}</text>'
    f'<rect x="24" y="48" width="{W - 48}" height="1" fill="{BORDER}"/>'
    f'{"".join(rows)}</svg>'
)

with open("uptime.svg", "w", encoding="utf-8") as f:
    f.write(svg)

md_lines = ["| URL | Status | Latency | Result |", "| --- | --- | --- | --- |"]
ups = 0
for r in results:
    ok = bool(r.get("ok"))
    ups += 1 if ok else 0
    md_lines.append(
        f"| {r.get('url', '?')} | `{r.get('status', '?')}` | "
        f"{r.get('ms', '?')}ms | **{'UP' if ok else 'DOWN'}** |"
    )
downs = len(results) - ups
table = "\n".join(md_lines)
block = (
    f"{table}\n\n*Updated {now} · {ups} up / {downs} down · "
    f"checked every 5 min by [ZeroColdStart](https://github.com/patilakshay111/zero-cold-start)*"
)

START = "<!-- ZERO-COLD-START-REPORT:START -->"
END = "<!-- ZERO-COLD-START-REPORT:END -->"
with open("README.md", encoding="utf-8") as f:
    readme = f.read()
if START not in readme or END not in readme:
    print("Report markers missing in README — leaving it untouched.")
else:
    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(f"{before}{START}\n{block}\n{END}{after}")
    print(f"README report updated ({ups} up / {downs} down).")

print(f"uptime.svg written ({len(results)} rows).")
