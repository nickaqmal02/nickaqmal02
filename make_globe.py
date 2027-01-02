"""Build skills_globe.svg: the stack icons spinning on a globe. Run: python make_globe.py"""

import base64
import math
import urllib.request
from pathlib import Path

ICONS = ("py pytorch sklearn matlab django fastapi laravel postgres sqlite redis swift rust tauri js ts "
         "react tailwind aws dynamodb docker kubernetes githubactions neovim linux bash git github postman").split()
W, H, CX, CY, R = 800, 640, 400, 320, 260
ICON, STEPS, SECONDS, TILT = 60, 60, 20, math.radians(18)


def fetch(name):
    req = urllib.request.Request(f"https://skillicons.dev/icons?i={name}", headers={"User-Agent": "profile-globe"})
    return base64.b64encode(urllib.request.urlopen(req, timeout=30).read()).decode()


def place(i, turn):
    """Where icon i is after `turn` of a full spin: screen x, y, size and depth (-1 back, 1 front)."""
    y = 1 - 2 * (i + 0.5) / len(ICONS)
    ring = math.sqrt(1 - y * y)
    a = i * math.pi * (3 - math.sqrt(5)) + 2 * math.pi * turn
    x, z = ring * math.cos(a), ring * math.sin(a)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    return CX + R * x, CY + R * y, 0.72 + 0.28 * z, z


css, defs, back, front = [], [], [], []
for i, name in enumerate(ICONS):
    defs.append(f'<image id="{name}" x="{-ICON / 2}" y="{-ICON / 2}" width="{ICON}" height="{ICON}" '
                f'href="data:image/svg+xml;base64,{fetch(name)}"/>')
    # Each icon is drawn twice, behind and in front of the globe lines, and only one copy shows.
    for side, layer in (("b", back), ("f", front)):
        frames = []
        for s in range(STEPS + 1):
            x, y, k, z = place(i, s / STEPS)
            shown = (z >= 0) == (side == "f")
            o = 0.6 + 0.4 * min(1, max(0, z) * 2) if side == "f" else 0.6 + 0.4 * z
            frames.append(f"{s * 100 / STEPS:.2f}%{{transform:translate({x:.1f}px,{y:.1f}px) scale({k:.3f});"
                          f"opacity:{o if shown else 0:.2f}}}")
        css.append(f"@keyframes {side}{i}{{{''.join(frames)}}}.{side}{i}{{animation:{side}{i} {SECONDS}s linear infinite}}")
        x, y, k, z = place(i, 0)
        o = 1 if (z >= 0) == (side == "f") else 0
        layer.append(f'<use class="{side}{i}" href="#{name}" transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" opacity="{o}"/>')

lines = [f'<circle cx="{CX}" cy="{CY}" r="{R}"/>']
lines += [f'<ellipse cx="{CX}" cy="{CY}" rx="{R * f}" ry="{R}"/>' for f in (0.35, 0.72)]
lines += [f'<ellipse cx="{CX}" cy="{CY + R * h * math.cos(TILT):.1f}" rx="{R * math.sqrt(1 - h * h):.1f}" '
          f'ry="{R * math.sqrt(1 - h * h) * math.sin(TILT):.1f}"/>' for h in (-0.6, 0, 0.6)]

# Glow behind the globe, twinkling stars, and two comets circling it.
glow = (f'<radialGradient id="glow"><stop offset="0" stop-color="#2f81f7" stop-opacity="0.30"/>'
        f'<stop offset="1" stop-color="#2f81f7" stop-opacity="0"/></radialGradient>')
sky = [f'<circle class="glow" cx="{CX}" cy="{CY}" r="{R + 50}" fill="url(#glow)"/>']
for n in range(46):
    sky.append(f'<circle class="star" cx="{(n * 173 + 37) % W}" cy="{(n * 97 + 53) % H}" r="{1 + n % 3 * 0.6}" '
               f'fill="#58a6ff" style="animation-delay:-{n % 11 * 0.4:.1f}s"/>')
comets = []
for angle, colour, secs in ((-18, "#58a6ff", 7), (24, "#a371f7", 11)):
    rx, ry = R + 45, R * 0.34
    orbit = f"M{CX - rx},{CY}a{rx},{ry} 0 1,0 {2 * rx},0a{rx},{ry} 0 1,0 {-2 * rx},0"
    comets.append(f'<g transform="rotate({angle} {CX} {CY})"><path d="{orbit}" fill="none" stroke="{colour}" stroke-opacity="0.22"/>'
                  f'<circle class="comet" r="5" fill="{colour}"><animateMotion dur="{secs}s" repeatCount="indefinite" path="{orbit}"/></circle></g>')
alive = (".glow{animation:glow 4s ease-in-out infinite}@keyframes glow{50%{opacity:.45}}"
         ".star{animation:star 4.4s ease-in-out infinite;opacity:.15}@keyframes star{50%{opacity:.9}}")

Path("skills_globe.svg").write_text(
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
    f'<style>{"".join(css)}{alive}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.comet{{display:none}}}}</style>'
    f'<defs>{glow}{"".join(defs)}</defs>{"".join(sky)}{"".join(back)}'
    f'<g fill="none" stroke="#2f81f7" stroke-opacity="0.28" stroke-width="1.2">{"".join(lines)}</g>'
    f'{"".join(front)}{"".join(comets)}</svg>\n', encoding="utf-8")
