#!/usr/bin/env python3
"""Render looping GIFs (< 1MB each) for every `.cr[data-gif]` element in
<set-folder>/creatives-animated.html.

Usage:  python render_gif.py <set-folder>
        (run make_animated.py first)

The sub-1MB recipe — all four parts matter:
  1. Animations confined to button + dot; background 100% static.
  2. 16 frames x 100ms = 1.6s loop at 10fps (periods divide the loop → seamless).
     Frames are PHASE-STEPPED deterministically: animations are paused and each
     frame is positioned with a negative animation-delay (-i*0.1s), so the loop is
     exact regardless of screenshot latency.
  3. ONE master palette from the middle frame (128 colors, MEDIANCUT), every frame
     quantized against it with dither=NONE — no per-frame palettes, no dither noise.
  4. save(loop=0, duration=100, disposal=2, optimize=True).
There is NO fallback size-reduction loop — if a GIF exceeds the budget, the design
(usually an animated/gradient background) is the problem.
"""
import sys
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

FRAMES = 16
DUR_MS = 100
COLORS = 128
SETTLE_MS = 700
BUDGET = 1024 * 1024  # 1MB ad-network cap


def main() -> None:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    src = folder / "creatives-animated.html"
    if not src.exists():
        sys.exit(f"not found: {src} — run make_animated.py first")
    out = folder / "out"
    out.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(device_scale_factor=2,
                                viewport={"width": 1400, "height": 1200})
        page.goto(src.as_uri())
        page.wait_for_timeout(SETTLE_MS)
        page.evaluate("document.fonts.ready")

        targets = page.evaluate(
            """[...document.querySelectorAll('.cr[data-gif][id]')].map(el => ({
                 id: el.id,
                 w: el.offsetWidth, h: el.offsetHeight,
                 name: el.dataset.out || `${el.id}_${el.offsetWidth}x${el.offsetHeight}`,
               }))"""
        )
        if not targets:
            sys.exit("no .cr[data-gif] elements found")

        set_phase = """(css) => {
            let s = document.getElementById('__phase');
            if (!s) { s = document.createElement('style'); s.id = '__phase';
                      document.head.appendChild(s); }
            s.textContent = css;
        }"""
        for t in targets:
            frames = []
            # سلکتور خصیصه‌ای — id عددی هم امن است
            loc = page.locator(f'[id="{t["id"]}"]')
            for i in range(FRAMES):
                offset = i * DUR_MS / 1000.0
                page.evaluate(set_phase,
                              "*,*::before,*::after{"
                              f"animation-delay:-{offset}s !important;"
                              "animation-play-state:paused !important;}")
                tmp = out / f"_f{i}.png"
                loc.screenshot(path=str(tmp))
                img = Image.open(tmp).convert("RGB")
                frames.append(img.resize((t["w"], t["h"]), Image.LANCZOS))
                tmp.unlink()

            master = frames[len(frames) // 2].quantize(colors=COLORS,
                                                       method=Image.MEDIANCUT)
            pfr = [f.quantize(palette=master, dither=Image.NONE) for f in frames]
            gif = out / f"{t['name']}.gif"
            pfr[0].save(gif, save_all=True, append_images=pfr[1:],
                        loop=0, duration=DUR_MS, disposal=2, optimize=True)
            size = gif.stat().st_size
            flag = "" if size <= BUDGET else "  ⚠️ OVER 1MB — fix the design"
            print(f"GIF  {gif.name}  {t['w']}x{t['h']}  {size // 1024}KB{flag}")
        browser.close()


if __name__ == "__main__":
    main()
