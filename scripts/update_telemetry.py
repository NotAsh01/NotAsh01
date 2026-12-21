#!/usr/bin/env python3
"""Regenerate the LIVE TELEMETRY panel from public GitHub data.
Run daily by .github/workflows/telemetry.yml; also runnable locally."""
import json, urllib.request, datetime, os

USER = "NotAsh01"
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "notash01-telemetry", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

try:
    u = get(f"https://api.github.com/users/{USER}")
    repos = get(f"https://api.github.com/users/{USER}/repos?per_page=100")
    followers, public = u["followers"], u["public_repos"]
    stars = sum(r["stargazers_count"] for r in repos)
except Exception:
    followers, public, stars = 1, 2, 0
synced = datetime.datetime.now(datetime.timezone.utc).strftime("%d %b %Y").upper()

THEMES = {
    "dark": dict(bg1="#0B0618", bg2="#170B33", card="#1E1040", text="#F3F0FF", muted="#B9AEE0",
                 faint="#7E72B8", violet="#8B5CF6", cyan="#22D3EE", gold="#F5C451", grid="#8B5CF6"),
    "light": dict(bg1="#F5F2FF", bg2="#E9E2FF", card="#FFFFFF", text="#1D1145", muted="#554A8A",
                  faint="#8A7FC0", violet="#7C3AED", cyan="#0891B2", gold="#B45309", grid="#7C3AED"),
}
STATS = [("REPOSITORIES", "11", "violet"), ("PUBLIC SHOWCASE", str(public), "cyan"),
         ("ITEMS SHIPPED", "250+", "gold"), ("SYSTEMS BUILT", "20+", "violet"),
         ("BUILDING SINCE", "2023", "cyan"), ("STATUS", "ONLINE", "gold")]

for name, t in THEMES.items():
    cards = ""
    for i, (label, value, ck) in enumerate(STATS):
        x = 64 + (i % 3) * 368; y = 128 + (i // 3) * 118
        dot = f'<circle class="pulse" cx="{x + 196}" cy="{y + 52}" r="7" fill="#34D399"/>' if value == "ONLINE" else ""
        cards += f"""
  <g class="rise" style="animation-delay:{i * 130}ms">
    <rect x="{x}" y="{y}" width="336" height="98" rx="16" fill="{t['card']}" fill-opacity=".65" stroke="{t[ck]}" stroke-opacity=".5"/>
    <rect x="{x}" y="{y}" width="336" height="4" rx="2" fill="{t[ck]}"/>
    <text x="{x + 28}" y="{y + 38}" fill="{t['faint']}" font-family="'Courier New', monospace" font-size="13" letter-spacing="3">{label}</text>
    <text x="{x + 28}" y="{y + 80}" fill="{t['text']}" font-family="Arial, sans-serif" font-size="40" font-weight="800" letter-spacing="2">{value}</text>{dot}
  </g>"""
    svg = f"""<svg width="1200" height="420" viewBox="0 0 1200 420" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Live telemetry: {followers} followers, {public} public repositories, {stars} stars, building since 2023, status online. Synced {synced}.">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{t['bg2']}"/><stop offset="1" stop-color="{t['bg1']}"/></linearGradient>
    <radialGradient id="nebula"><stop stop-color="{t['violet']}" stop-opacity=".38"/><stop offset="1" stop-color="{t['violet']}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M48 0H0V48" stroke="{t['grid']}" stroke-opacity=".10"/></pattern>
    <clipPath id="panelClip"><rect width="1200" height="420" rx="26"/></clipPath>
    <style>
      .rise {{ animation: rise .9s cubic-bezier(.2,.8,.2,1) both; }}
      @keyframes rise {{ from {{ transform: translateY(26px); opacity: 0; }} to {{ transform: translateY(0); opacity: 1; }} }}
      .pulse {{ animation: pulse 1.9s ease-in-out infinite; }}
      @keyframes pulse {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
      .ecg {{ stroke-dasharray: 1400; animation: ecg 4.4s linear infinite; }}
      @keyframes ecg {{ from {{ stroke-dashoffset: 1400; }} to {{ stroke-dashoffset: -1400; }} }}
      .radar {{ transform-box: fill-box; transform-origin: center; animation: radar 5s linear infinite; }}
      @keyframes radar {{ to {{ transform: rotate(360deg); }} }}
    </style>
  </defs>
  <g clip-path="url(#panelClip)">
    <rect width="1200" height="420" fill="url(#bg)"/><rect width="1200" height="420" fill="url(#grid)"/>
    <ellipse cx="1060" cy="40" rx="380" ry="180" fill="url(#nebula)"/>
    <polyline class="ecg" points="0,392 180,392 220,392 245,362 275,414 300,392 520,392 560,392 585,362 615,414 640,392 860,392 900,392 925,362 955,414 980,392 1200,392" stroke="{t['cyan']}" stroke-opacity=".55" stroke-width="2.4" fill="none" stroke-linejoin="round"/>
  </g>
  <rect x="1.5" y="1.5" width="1197" height="417" rx="26" stroke="{t['violet']}" stroke-opacity=".55" stroke-width="2"/>
  <text x="64" y="72" fill="{t['cyan']}" font-family="'Courier New', monospace" font-size="17" letter-spacing="3">04</text>
  <text x="118" y="72" fill="{t['text']}" font-family="Arial, sans-serif" font-size="31" font-weight="800" letter-spacing="7">LIVE TELEMETRY</text>
  <rect x="64" y="88" width="72" height="4" rx="2" fill="{t['gold']}"/>
  <g class="radar"><path d="M1084 66 L1116 44 A40 40 0 0 1 1124 66 Z" fill="{t['cyan']}" fill-opacity=".35"/></g>
  <circle cx="1084" cy="66" r="40" stroke="{t['cyan']}" stroke-opacity=".5" fill="none"/>
  <circle cx="1084" cy="66" r="24" stroke="{t['cyan']}" stroke-opacity=".35" fill="none"/>
  <circle cx="1084" cy="66" r="4" fill="{t['cyan']}"/>
  <text x="1136" y="112" fill="{t['faint']}" font-family="'Courier New', monospace" font-size="12.5" letter-spacing="2" text-anchor="end">SYNCED {synced}</text>
{cards}
</svg>
"""
    out = os.path.join(os.path.dirname(__file__), "..", "assets", f"telemetry-{name}.svg")
    open(os.path.normpath(out), "w").write(svg)
    print("wrote", os.path.normpath(out))
