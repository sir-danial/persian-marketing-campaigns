#!/usr/bin/env python3
"""Create creatives-animated.html from creatives.html by injecting animation CSS.

Usage:  python make_animated.py <set-folder> [accent-hex]
        accent-hex default: #00E676 — pass the brand accent so the CTA glow matches.

Only THREE animations, all confined to tiny regions (this is what keeps the GIFs
under the 1MB ad-network budget — the background must stay static):
  1. .cr .cta        pulse (scale + glow)        0.8s
  2. .cr .cta::after shine sweep across button   1.6s
  3. .cr .dot        opacity blink               0.8s

Divisor rule: every period must exactly divide the GIF loop
(render_gif.py: 16 frames x 100ms = 1.6s), or the loop visibly jumps.
"""
import sys
import pathlib


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    orig = h
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or any(c not in "0123456789abcdefABCDEF" for c in h):
        sys.exit(f"invalid hex color: {orig!r} (expected #RRGGBB or #RGB)")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("usage: make_animated.py <set-folder> [accent-hex]")
    folder = pathlib.Path(sys.argv[1]).resolve()
    if len(sys.argv) > 2:
        accent = sys.argv[2]
    else:
        accent = "#00E676"
        print("⚠️ no accent hex passed — defaulting to #00E676 (source-project "
              "green); pass your brand hex as the 2nd argument", file=sys.stderr)
    r, g, b = hex_to_rgb(accent)

    anim_css = f"""
<style>
/* injected by make_animated.py — periods must divide the 1.6s GIF loop */
.cr .cta {{
  position: relative; overflow: hidden;
  animation: ctaPulse 0.8s ease-in-out infinite;
}}
@keyframes ctaPulse {{
  0%, 100% {{ transform: scale(1);     box-shadow: 0 0 0 0 rgba({r},{g},{b},.45); }}
  50%      {{ transform: scale(1.035); box-shadow: 0 0 14px 2px rgba({r},{g},{b},.55); }}
}}
.cr .cta::after {{
  content: ""; position: absolute; top: 0; bottom: 0; left: -55%; width: 45%;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,.5), transparent);
  transform: skewX(-18deg);
  animation: ctaShine 1.6s linear infinite;
}}
@keyframes ctaShine {{ 0% {{ left: -55%; }} 100% {{ left: 135%; }} }}
.cr .dot {{ animation: dotBlink 0.8s ease-in-out infinite; }}
@keyframes dotBlink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .3; }} }}
</style>
"""

    src = folder / "creatives.html"
    if not src.exists():
        sys.exit(f"not found: {src}")
    html = src.read_text(encoding="utf-8")
    if "</head>" not in html:
        sys.exit("creatives.html has no </head> to inject into")
    dst = folder / "creatives-animated.html"
    dst.write_text(html.replace("</head>", anim_css + "\n</head>", 1), encoding="utf-8")
    print(f"wrote {dst}  (accent {accent})")


if __name__ == "__main__":
    main()
