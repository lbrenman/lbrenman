#!/usr/bin/env python3
"""Draw an ink-style timeline of every public repo in a GitHub account.

Writes assets/history-light.svg and assets/history-dark.svg.
Usage: python3 scripts/history.py [repos.json]
Without a file it fetches repos from the GitHub search API (uses GITHUB_TOKEN if set).
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request

USER = os.environ.get("PROFILE_USER", "lbrenman")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")

PAL = {
    "light": dict(ink="#1f1d1a", sub="#5c564d", muted="#8a8274", line="#d9cfbd", bg1="#f5efe3", bg2="#ece3d2",
                  ai="#7c3aed", api="#0891b2", play="#8a8274", iot="#b91c1c"),
    "dark": dict(ink="#efe8da", sub="#bdb4a4", muted="#8f8778", line="#3a362f", bg1="#1f1d19", bg2="#272420",
                 ai="#a78bfa", api="#38bdd8", play="#a39a8a", iot="#e0453f"),
}
KINDS = [
    ("iot", ("m5-", "stackchan", "stockchan", "esp32", "puppy")),
    ("play", ("codespace", "playground")),
    ("ai", ("ai", "mcp", "agent", "a2a", "claude", "llm", "gpt", "openai", "mistral", "groq", "voice",
            "classif", "sentiment", "rekognition", "tensorflow", "toxicity", "chat", "skill", "comprehend")),
]
LABELS = [("api", "APIs and integration"), ("ai", "AI, MCP and agents"), ("play", "Dev playgrounds"), ("iot", "IoT and devices")]


SHORT = {"ai", "mcp", "a2a", "llm", "gpt"}


def kind(name):
    n = name.lower()
    tokens = set(re.split(r"[^a-z0-9]+", re.sub(r"([a-z])([A-Z])", r"\1 \2", name).lower()))
    for k, words in KINDS:
        if any((w in tokens) if w in SHORT else (w in n) for w in words):
            return k
    return "api"


def fetch():
    repos, page = [], 1
    token = os.environ.get("GITHUB_TOKEN")
    while True:
        url = f"https://api.github.com/search/repositories?q=user:{USER}&per_page=100&page={page}"
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-history"})
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        items = json.load(urllib.request.urlopen(req))["items"]
        repos += [{"name": i["name"], "created_at": i["created_at"]} for i in items]
        if len(items) < 100 or page >= 10:
            return repos
        page += 1


def svg(repos, mode):
    c = PAL[mode]
    dates = sorted(dt.date.fromisoformat(r["created_at"][:10]) for r in repos)
    start = dt.date(dates[0].year, 1, 1)
    today = dt.date.today()
    months = (today.year - start.year) * 12 + today.month - start.month + 1
    W, H, X0, X1, BASE = 1200, 330, 60, 1150, 250
    step = (X1 - X0) / months
    cols = {}
    for r in sorted(repos, key=lambda r: (r["created_at"], kind(r["name"]))):
        d = dt.date.fromisoformat(r["created_at"][:10])
        m = (d.year - start.year) * 12 + d.month - start.month
        cols.setdefault(m, []).append(r)
    dots = []
    for m, rs in cols.items():
        x = X0 + (m + 0.5) * step
        for i, r in enumerate(rs):
            y = BASE - 10 - i * 10
            dots.append(f'<circle cx="{x:.1f}" cy="{y}" r="4" fill="{c[kind(r["name"])]}" opacity=".9">'
                        f'<title>{html.escape(r["name"])} ({r["created_at"][:7]})</title></circle>')
    years = []
    for y in range(start.year, today.year + 1):
        x = X0 + ((y - start.year) * 12) * step
        n = sum(1 for d in dates if d.year == y)
        years.append(f'<path d="M{x:.1f} {BASE+2}v10" stroke="{c["muted"]}" stroke-width="1.5"/>'
                     f'<text x="{x+4:.1f}" y="{BASE+30}" font-family="Georgia,serif" font-size="17" fill="{c["ink"]}">{y}</text>'
                     f'<text x="{x+4:.1f}" y="{BASE+50}" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="12" fill="{c["muted"]}">{n} repos</text>')
    legend, lx = [], 60
    for k, label in LABELS:
        legend.append(f'<circle cx="{lx}" cy="34" r="5" fill="{c[k]}"/><text x="{lx+12}" y="39" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="13" fill="{c["sub"]}">{label}</text>')
        lx += 30 + len(label) * 7.6
    total = f'<text x="1150" y="40" text-anchor="end" font-family="Georgia,serif" font-size="20" fill="{c["ink"]}">{len(repos)} public repos since {dates[0].year}</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Timeline of {len(repos)} GitHub repositories">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c['bg1']}"/><stop offset="1" stop-color="{c['bg2']}"/></linearGradient>
 <filter id="ink" x="-5%" y="-50%" width="110%" height="200%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="3" seed="9"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
</defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#bg)" stroke="{c['line']}"/>
{''.join(legend)}
{total}
<path d="M{X0-10} {BASE} C400 {BASE-3} 800 {BASE+3} {X1+10} {BASE-1}" fill="none" stroke="{c['ink']}" stroke-width="5" stroke-linecap="round" opacity=".85" filter="url(#ink)"/>
{''.join(years)}
{''.join(dots)}
</svg>
'''


def main():
    repos = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else fetch()
    for mode in PAL:
        with open(os.path.join(OUT, f"history-{mode}.svg"), "w") as f:
            f.write(svg(repos, mode))
    print(f"{len(repos)} repos drawn")


if __name__ == "__main__":
    main()
