#!/usr/bin/env python3
"""Generate the SVG assets for the profile README. Edit the data below."""
import json, os, urllib.request
from html import escape
from pathlib import Path

USER = "MortalSyndrome"
PROJECTS = [  # repo name, description lines, tag
    ("linux-terminal-mastery", ["A free Persian course that takes you", "from first command to power user."], "Course"),
    ("Black-Void-Packages", ["Security and auditing tools for", "Void Linux, packaged for XBPS."], "XBPS"),
    ("void-arsenal", ["Unofficial Void templates for software", "the official tree cannot ship."], "Packaging"),
]
TOOLS = ["Python", "Rust", "TypeScript", "JavaScript", "Node.js", "Bash", "SQLite", "React",
         "Vite", "Tauri", "HTML5", "Git", "Neovim", "Figma", "Aseprite", "Godot"]
DISTROS = ["Void Linux", "NixOS", "Arch", "Artix", "Ubuntu", "Linux Mint", "Debian", "Kali", "BlackArch"]

THEMES = {
    "dark":  dict(bg="#101713", line="#26382d", fg="#e8f3ec", sub="#91c5a0", acc="#5fae7f"),
    "light": dict(bg="#f3f8f4", line="#cfe0d5", fg="#12231a", sub="#3f6b50", acc="#2f7a50"),
}
SANS = "-apple-system,'Segoe UI',Inter,Ubuntu,sans-serif"
MONO = "ui-monospace,'JetBrains Mono','DejaVu Sans Mono',monospace"
ASSETS = Path(__file__).resolve().parent.parent / "assets"

def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            "<style>.in{animation:in .9s cubic-bezier(.2,1.5,.4,1) backwards}"
            "@keyframes in{from{opacity:0;transform:translateY(16px)}}"
            ".spin{animation:spin 24s linear infinite;transform-box:fill-box;transform-origin:center}"
            "@keyframes spin{to{transform:rotate(360deg)}}"
            "@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"
            f"{body}</svg>")

def text(x, y, s, size, fill, font=SANS, weight=400, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" {extra}>{escape(s)}</text>')

def box(x, y, w, h, c, r=14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c["bg"]}" stroke="{c["line"]}"/>'

def hero(c):
    b = box(1, 1, 898, 298, c, 22)
    b += f'<g class="in">{text(48, 122, USER, 54, c["fg"], weight=800)}</g>'
    b += f'<g class="in" style="animation-delay:.15s">{text(48, 166, "Developer, designer and Linux enthusiast.", 21, c["sub"])}</g>'
    b += f'<g class="in" style="animation-delay:.3s">{text(48, 232, "$ sudo xbps-install -Su curiosity", 17, c["acc"], MONO)}</g>'
    # the "void": concentric rings turning around an empty centre
    for i, (r, dash) in enumerate([(100, "150 40"), (76, "60 22"), (52, "230 90")]):
        b += (f'<circle class="spin" style="animation-duration:{24 - i*7}s" cx="742" cy="150" r="{r}" fill="none" '
              f'stroke="{c["acc"]}" stroke-width="{10 - i*2}" stroke-dasharray="{dash}" stroke-linecap="round" opacity="{1 - i*.25}"/>')
    return svg(900, 300, b)

def heading(c, title):
    return svg(900, 64, text(2, 42, title, 28, c["fg"], weight=700)
               + f'<path d="M2 58H898" stroke="{c["line"]}" stroke-width="2"/>'
               + f'<path d="M2 58H72" stroke="{c["acc"]}" stroke-width="4"/>')

def button(c, label):
    w = 44 + len(label) * 9
    return svg(w, 44, box(1, 1, w - 2, 42, c, 21)
               + text(w / 2, 28, label, 15, c["fg"], weight=600, extra='text-anchor="middle"'))

def card(c, name, desc, tag, stars):
    b = box(1, 1, 438, 168, c)
    b += text(24, 42, name, 20, c["fg"], weight=700)
    for i, line in enumerate(desc):
        b += text(24, 76 + i * 22, line, 15, c["sub"])
    b += f'<circle cx="30" cy="140" r="5" fill="{c["acc"]}"/>' + text(42, 145, tag, 13, c["sub"], MONO)
    if stars is not None:
        b += text(416, 145, f"★ {stars}", 14, c["acc"], MONO, extra='text-anchor="end"')
    return svg(440, 170, f'<g class="in">{b}</g>')

def chips(c):
    b, y, n = "", 8, 0
    for row_set in (TOOLS, DISTROS):
        widths = [34 + len(t) * 9 for t in row_set]
        rows, row = [], []
        for t, w in zip(row_set, widths):
            if row and sum(a + 10 for _, a in row) + w > 880:
                rows.append(row); row = []
            row.append((t, w))
        rows.append(row)
        for row in rows:
            x = (900 - sum(w + 10 for _, w in row) + 10) / 2
            for t, w in row:
                b += (f'<g class="in" style="animation-delay:{n*.04:.2f}s">' + box(x, y, w, 36, c, 18)
                      + text(x + w / 2, y + 23, t, 14, c["fg"], MONO, extra='text-anchor="middle"') + "</g>")
                x += w + 10; n += 1
            y += 46
        y += 14
    return svg(900, y, b)

def stars_of(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{USER}/{repo}")
    if os.getenv("GITHUB_TOKEN"):
        req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return json.load(r)["stargazers_count"]
    except Exception as e:
        print(f"stars unavailable for {repo}: {e}")
        return None

def main():
    ASSETS.mkdir(exist_ok=True)
    stars = {p[0]: stars_of(p[0]) for p in PROJECTS}
    for mode, c in THEMES.items():
        files = {"hero": hero(c), "toolbox": chips(c),
                 "h-projects": heading(c, "Featured projects"), "h-toolbox": heading(c, "Toolbox"),
                 "h-activity": heading(c, "Activity"),
                 "btn-projects": button(c, "Browse projects"), "btn-course": button(c, "Read the Linux course"),
                 "footer": svg(900, 60, text(450, 36, "Thanks for stopping by.", 16, c["sub"], MONO, extra='text-anchor="middle"'))}
        for name, desc, tag in PROJECTS:
            files[f"card-{name}"] = card(c, name, desc, tag, stars[name])
        for name, data in files.items():
            (ASSETS / f"{name}-{mode}.svg").write_text(data, encoding="utf-8")

if __name__ == "__main__":
    main()
