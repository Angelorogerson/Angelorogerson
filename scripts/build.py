"""Baut alle Profil-Grafiken (hell + dunkel).

  python scripts/build.py            -> Header + dynamische Panels (Live-Daten)
  python scripts/build.py --offline  -> nur Header, Panels aus Beispieldaten

Dynamisch: Health-Check der Live-Demos und die letzten oeffentlichen Commits.
Gestaltung "Live-Testlauf": ein Akzent (Petrol), Systemschriften, ruhige
Einblend-Animationen, die einmal laufen und dann stehen bleiben.
prefers-reduced-motion schaltet alle Animationen ab.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
USER = "Angelorogerson"
TARGETS = [  # (Name, URL) – nur eigene, oeffentliche Demos
    ("portfolio", "https://portfolio-murex-five-26.vercel.app/"),
    ("gitv", "https://gitv-platform.onrender.com/"),
    ("hobbook", "https://hobbook.rogerstalom.workers.dev/"),
]
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
THEMES = {
    "light": dict(bg="#ffffff", panel="#f6f8fa", fg="#1f2328", muted="#59636e", rule="#d1d9e0",
                  accent="#0f766e", tint="#e6f4f1", warn="#9a6700", bad="#cf222e"),
    "dark": dict(bg="#0d1117", panel="#151b23", fg="#f0f6fc", muted="#9198a1", rule="#3d444d",
                 accent="#2dd4bf", tint="#11302c", warn="#d29922", bad="#f85149"),
}
BASE_CSS = """
.in{opacity:0;animation:in .6s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;opacity:1!important;stroke-dashoffset:0!important;transform:none!important}}
"""


def esc(s: str) -> str:
    return html.escape(s, quote=True)


# --------------------------------------------------------------------------- Header
def header(t: dict) -> str:
    W, H = 880, 230
    cells = []
    for i in range(15):
        r, c = divmod(i, 5)
        x, y = 652 + c * 44, 52 + r * 44
        d = 0.9 + i * 0.09  # Testlauf: ein Haekchen nach dem anderen
        cells.append(
            f'<rect class="in" style="animation-delay:{d - .25:.2f}s" x="{x}" y="{y}" width="34" height="34" rx="6" fill="{t["tint"]}"/>'
            f'<path class="tick" style="animation-delay:{d:.2f}s" d="M{x+9} {y+17.5} l6 6 l10 -11.5"/>'
        )
    css = BASE_CSS + f"""
.tick{{fill:none;stroke:{t['accent']};stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;
      stroke-dasharray:24;stroke-dashoffset:24;animation:draw .35s ease-out forwards}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
.bar{{transform-origin:0 0;transform:scaleX(0);animation:grow 1.6s .9s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
"""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Angelo Rogerson Talom Zebaze. Software engineer, testing first.">
<style>{css}</style>
<rect width="{W}" height="{H}" fill="{t['bg']}"/>
<text class="in" x="0" y="58" font-family="{MONO}" font-size="19" letter-spacing="2.5" fill="{t['accent']}">SOFTWARE ENGINEER · TESTING FIRST</text>
<text class="in" style="animation-delay:.15s" x="0" y="124" font-family="{SANS}" font-size="58" font-weight="700" letter-spacing="-1" fill="{t['fg']}">Angelo Rogerson</text>
<text class="in" style="animation-delay:.3s" x="0" y="186" font-family="{SANS}" font-size="58" font-weight="700" letter-spacing="-1" fill="{t['fg']}">Talom Zebaze</text>
<rect x="0" y="208" width="64" height="5" rx="2.5" fill="{t['rule']}"/>
<rect class="bar" x="0" y="208" width="64" height="5" rx="2.5" fill="{t['accent']}"/>
{''.join(cells)}
<line x1="0" y1="{H-1}" x2="{W}" y2="{H-1}" stroke="{t['rule']}"/>
</svg>
'''


# --------------------------------------------------------------------------- Daten
def http_get(url: str, headers: dict | None = None, timeout: int = 60):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-check", **(headers or {})})
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return r.status, (time.perf_counter() - t0) * 1000, body
    except urllib.error.HTTPError as e:
        return e.code, (time.perf_counter() - t0) * 1000, b""
    except Exception:
        return None, (time.perf_counter() - t0) * 1000, b""


def health() -> list[dict]:
    rows = []
    for name, url in TARGETS:
        code, ms, _ = http_get(url)
        if code is not None and code < 400 and ms > 8000:
            state = "cold"  # Free-Tier wacht auf (Render schlaeft nach Inaktivitaet)
        elif code is not None and code < 400:
            state = "ok"
        else:
            state = "down"
        rows.append(dict(name=name, host=re.sub(r"^https?://|/$", "", url), code=code, ms=ms, state=state))
    return rows


def commits(limit: int = 5) -> list[dict]:
    """Letzte eigene Commits aus den zuletzt gepushten oeffentlichen Repos (ohne Forks)."""
    token = os.environ.get("GITHUB_TOKEN")
    hdr = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {token}"} if token else {})}
    code, _, body = http_get(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=10&type=owner", hdr, 30)
    if code != 200:
        return []
    out = []
    for repo in json.loads(body):
        if repo.get("fork") or repo.get("private") or repo["name"] == USER:
            continue
        code, _, body = http_get(f"https://api.github.com/repos/{USER}/{repo['name']}/commits?per_page=5&author={USER}", hdr, 30)
        if code != 200:
            continue
        for c in json.loads(body):
            msg = c["commit"]["message"].splitlines()[0].strip()
            if msg.lower().startswith("merge") or "[skip" in msg:
                continue
            when = dt.datetime.fromisoformat(c["commit"]["committer"]["date"].replace("Z", "+00:00"))
            out.append(dict(repo=repo["name"], msg=msg, sha=c["sha"][:7], when=when))
        if len(out) >= limit * 3:
            break
    out.sort(key=lambda r: r["when"], reverse=True)
    return out[:limit]


def ago(when: dt.datetime, now: dt.datetime) -> str:
    s = (now - when).total_seconds()
    for unit, n in (("d", 86400), ("h", 3600), ("m", 60)):
        if s >= n:
            return f"{int(s // n)}{unit} ago"
    return "just now"


# --------------------------------------------------------------------------- Panels
def panel(t: dict, title: str, sub: str, rows_svg: str, n_rows: int, label: str, row_h: int = 44) -> str:
    W = 600
    H = 92 + n_rows * row_h + 20
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(label)}">
<style>{BASE_CSS}
.pulse{{animation:pulse 2.4s ease-in-out infinite}}
.bar{{transform-box:fill-box;transform-origin:0 50%;transform:scaleX(0);animation:grow 1s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes grow{{to{{transform:scaleX(1)}}}}
@keyframes pulse{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
</style>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="12" fill="{t['panel']}" stroke="{t['rule']}"/>
<text x="24" y="42" font-family="{SANS}" font-size="20" font-weight="700" fill="{t['fg']}">{esc(title)}</text>
<text x="24" y="66" font-family="{MONO}" font-size="14" fill="{t['muted']}">{esc(sub)}</text>
<line x1="24" y1="82" x2="{W-24}" y2="82" stroke="{t['rule']}"/>
{rows_svg}
</svg>
'''


def health_svg(t: dict, rows: list[dict], stamp: str) -> str:
    col = {"ok": t["accent"], "cold": t["warn"], "down": t["bad"]}
    word = {"ok": "PASS", "cold": "SLOW", "down": "FAIL"}
    out = []
    for i, r in enumerate(rows):
        y = 92 + i * 44 + 26
        c = col[r["state"]]
        code = r["code"] if r["code"] is not None else "—"
        bar = max(6, min(1.0, r["ms"] / 3000) * 170)  # 3 s = voller Balken
        out.append(f'''<g class="in" style="animation-delay:{.2 + i * .18:.2f}s">
<circle class="{'pulse' if r['state'] == 'ok' else ''}" cx="32" cy="{y-6}" r="6" fill="{c}"/>
<text x="52" y="{y}" font-family="{MONO}" font-size="18" fill="{t['fg']}">{esc(r['name'])}</text>
<rect x="200" y="{y-11}" width="170" height="8" rx="4" fill="{t['rule']}" opacity=".6"/>
<rect class="bar" style="animation-delay:{.4 + i * .18:.2f}s" x="200" y="{y-11}" width="{bar:.0f}" height="8" rx="4" fill="{c}"/>
<text x="490" y="{y}" text-anchor="end" font-family="{MONO}" font-size="16" fill="{t['muted']}">{code} · {r['ms']/1000:.1f}s</text>
<text x="576" y="{y}" text-anchor="end" font-family="{MONO}" font-size="16" font-weight="700" fill="{c}">{word[r['state']]}</text>
</g>''')
    passed = sum(r["state"] != "down" for r in rows)
    label = "Live checks: " + ", ".join(f"{r['name']} {word[r['state']]}" for r in rows)
    return panel(t, "Live checks", f"{passed}/{len(rows)} reachable · {stamp}", "".join(out), len(rows), label)


def commits_svg(t: dict, rows: list[dict], stamp: str, now: dt.datetime) -> str:
    out = []
    if not rows:
        rows_svg = f'<text x="24" y="118" font-family="{MONO}" font-size="15" fill="{t["muted"]}">no public commits in the last 90 days</text>'
        return panel(t, "Recent commits", stamp, rows_svg, 1, "No recent public commits")
    for i, r in enumerate(rows):
        y = 92 + i * 62 + 28
        msg = r["msg"] if len(r["msg"]) <= 54 else r["msg"][:53] + "…"
        out.append(f'''<g class="in" style="animation-delay:{.2 + i * .15:.2f}s">
<text x="24" y="{y}" font-family="{SANS}" font-size="18" fill="{t['fg']}">{esc(msg)}</text>
<text x="24" y="{y+24}" font-family="{MONO}" font-size="14" fill="{t['muted']}"><tspan fill="{t['accent']}">{r['sha']}</tspan>  {esc(r['repo'])} · {ago(r['when'], now)}</text>
</g>''')
    label = "Recent commits: " + "; ".join(f"{r['repo']}: {r['msg']}" for r in rows)
    return panel(t, "Recent commits", f"public activity · {stamp}", "".join(out), len(rows), label, 62)


# --------------------------------------------------------------------------- README-Text
def update_readme(rows: list[dict], stamp: str) -> None:
    readme = ROOT / "README.md"
    text = readme.read_text(encoding="utf-8")
    word = {"ok": "reachable", "cold": "reachable (cold start)", "down": "not reachable"}
    line = "Last check " + stamp + ": " + " · ".join(f"{r['name']} {word[r['state']]}" for r in rows)
    new = re.sub(r"(<!-- status:start -->).*?(<!-- status:end -->)",
                 lambda m: f"{m.group(1)}<sub>{esc(line)}</sub>{m.group(2)}", text, flags=re.S)
    readme.write_text(new, encoding="utf-8")


def main() -> None:
    offline = "--offline" in sys.argv
    ASSETS.mkdir(exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc)
    stamp = now.strftime("%Y-%m-%d %H:%M UTC")
    if offline:
        h = [dict(name=n, host=re.sub(r"^https?://|/$", "", u), code=200, ms=420, state="ok") for n, u in TARGETS]
        c = []
    else:
        h, c = health(), commits()
    for mode, t in THEMES.items():
        (ASSETS / f"header-{mode}.svg").write_text(header(t), encoding="utf-8")
        (ASSETS / f"health-{mode}.svg").write_text(health_svg(t, h, stamp), encoding="utf-8")
        (ASSETS / f"commits-{mode}.svg").write_text(commits_svg(t, c, stamp, now), encoding="utf-8")
    if not offline:
        update_readme(h, stamp)
    print(json.dumps({"health": [(r["name"], r["state"], r["code"], round(r["ms"])) for r in h],
                      "commits": len(c)}))


if __name__ == "__main__":
    main()
