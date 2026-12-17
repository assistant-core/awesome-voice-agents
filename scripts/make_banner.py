"""Generate assets/banner-{dark,light}.svg: a turn-taking conversation as two waveforms.

    python3 scripts/make_banner.py assets

The left waveform (the user) talks, the orb in the middle (the agent) thinks, the right
waveform (the agent's voice) answers. Pure SVG + CSS, system fonts, no external resources.
"""
import math
import random
import sys
from pathlib import Path

W, H = 1600, 400
CY = 178  # waveform centre line
BAR_W, STEP = 10, 18
LOOP = 6  # seconds for one exchange

PALETTES = {
    "dark": dict(bg1="#0d1117", bg2="#141a3a", bg3="#0b2530", grid="#ffffff", grid_op=0.05,
                 c1="#22d3ee", c2="#a78bfa", c3="#fb7185", text="#8b949e", orb_core="#ede9fe"),
    "light": dict(bg1="#ffffff", bg2="#f1f0ff", bg3="#ecfeff", grid="#1f2328", grid_op=0.06,
                  c1="#0891b2", c2="#7c3aed", c3="#e11d48", text="#57606a", orb_core="#ffffff"),
}


def bars(x0: float, x1: float, seed: int, cls: str) -> str:
    rnd = random.Random(seed)
    out = []
    n = int((x1 - x0) // STEP)
    for i in range(n):
        x = x0 + i * STEP
        t = i / (n - 1)
        envelope = math.sin(math.pi * t) ** 0.8  # quiet at the edges
        h = 14 + 150 * envelope * (0.45 + 0.55 * abs(math.sin(i * 0.9 + seed)) * rnd.uniform(0.7, 1.0))
        dur = rnd.uniform(0.55, 1.1)
        delay = -rnd.uniform(0, 1.2)
        out.append(
            f'<rect class="b" x="{x:.0f}" y="{CY - h / 2:.1f}" width="{BAR_W}" height="{h:.1f}" rx="5" '
            f'style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s"/>'
        )
    return f'<g class="{cls}">' + "".join(out) + "</g>"


def svg(p: dict) -> str:
    dots = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x in range(40, W, 40) for y in range(40, H, 40)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">
<title id="t">A voice conversation: the user speaks, the agent thinks, the agent answers</title>
<desc id="d">Two animated sound waves on either side of a glowing orb, labelled listen, think and speak.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{p['bg1']}"/><stop offset=".55" stop-color="{p['bg2']}"/><stop offset="1" stop-color="{p['bg3']}"/>
  </linearGradient>
  <linearGradient id="wave" gradientUnits="userSpaceOnUse" x1="140" y1="0" x2="1460" y2="0">
    <stop offset="0" stop-color="{p['c1']}"/><stop offset=".5" stop-color="{p['c2']}"/><stop offset="1" stop-color="{p['c3']}"/>
  </linearGradient>
  <radialGradient id="orb">
    <stop offset="0" stop-color="{p['orb_core']}"/><stop offset=".35" stop-color="{p['c2']}"/><stop offset="1" stop-color="{p['c2']}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
</defs>
<style>
  .b {{ fill: url(#wave); transform-box: fill-box; transform-origin: center; animation: talk ease-in-out infinite alternate; }}
  .you, .agent {{ transform-origin: 0 {CY}px; animation: {LOOP}s ease-in-out infinite; }}
  .you {{ animation-name: you; }}
  .agent {{ animation-name: agent; }}
  .halo {{ transform-box: fill-box; transform-origin: center; animation: think {LOOP}s ease-in-out infinite; }}
  .ring {{ fill: none; stroke: {p['c2']}; stroke-width: 2; transform-box: fill-box; transform-origin: center; animation: ring {LOOP}s ease-out infinite; }}
  .label {{ font: 600 22px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; letter-spacing: 7px; fill: {p['text']}; text-anchor: middle; }}
  @keyframes talk {{ from {{ transform: scaleY(.35); }} to {{ transform: scaleY(1); }} }}
  @keyframes you {{ 0%, 38% {{ transform: scaleY(1); opacity: 1; }} 46%, 92% {{ transform: scaleY(.25); opacity: .45; }} 100% {{ transform: scaleY(1); opacity: 1; }} }}
  @keyframes agent {{ 0%, 50% {{ transform: scaleY(.25); opacity: .45; }} 58%, 90% {{ transform: scaleY(1); opacity: 1; }} 98%, 100% {{ transform: scaleY(.25); opacity: .45; }} }}
  @keyframes think {{ 0%, 36% {{ transform: scale(.85); opacity: .55; }} 46%, 54% {{ transform: scale(1.12); opacity: 1; }} 64%, 100% {{ transform: scale(.92); opacity: .7; }} }}
  @keyframes ring {{ 0%, 40% {{ transform: scale(.6); opacity: 0; }} 44% {{ opacity: .8; }} 62%, 100% {{ transform: scale(1.9); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <g fill="{p['grid']}" opacity="{p['grid_op']}">{dots}</g>
  {bars(140, 690, 3, "you")}
  {bars(928, 1478, 7, "agent")}
  <circle class="ring" cx="800" cy="{CY}" r="58"/>
  <circle class="halo" cx="800" cy="{CY}" r="96" fill="url(#orb)"/>
  <circle cx="800" cy="{CY}" r="30" fill="{p['orb_core']}" opacity=".95"/>
  <circle cx="800" cy="{CY}" r="30" fill="none" stroke="{p['c2']}" stroke-width="3"/>
  <text class="label" x="406" y="330">LISTEN</text>
  <text class="label" x="800" y="330">THINK</text>
  <text class="label" x="1194" y="330">SPEAK</text>
</g>
</svg>
"""


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, p in PALETTES.items():
        (out / f"banner-{name}.svg").write_text(svg(p), encoding="utf-8")
        print(out / f"banner-{name}.svg")
