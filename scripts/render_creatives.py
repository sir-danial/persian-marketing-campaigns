#!/usr/bin/env python3
"""Render every `.cr[id]` element in <folder>/creatives.html to an exact-size PNG.

Usage:  python render_creatives.py <set-folder>

Conventions (see references/creatives.md):
  - each creative:  <div class="cr" id="b970" data-out="banner_970x250"
                         style="width:970px;height:250px">
  - output name  = data-out (fallback: <id>_<w>x<h>)
  - outputs go to <set-folder>/out/

Technique: screenshot at device_scale_factor=2 in REAL Chrome (correct Persian
shaping), then LANCZOS-downscale to the exact ad size → crisp text.
Requires: pip install playwright pillow  (uses the system Chrome, no download).
"""
import sys
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

SETTLE_MS = 700  # let fonts/layout settle before shooting


def main() -> None:
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    src = folder / "creatives.html"
    if not src.exists():
        sys.exit(f"not found: {src}")
    out = folder / "out"
    out.mkdir(exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch(channel="chrome", headless=True)
        page = browser.new_page(device_scale_factor=2,
                                viewport={"width": 1400, "height": 1200})
        page.goto(src.as_uri())
        page.wait_for_timeout(SETTLE_MS)
        page.evaluate("document.fonts.ready")  # never capture the fallback font
        if not page.evaluate("document.fonts.size"):
            print("⚠️ no @font-face fonts loaded — screenshots will use the system "
                  "fallback font; add your brand font before shipping", file=sys.stderr)

        creatives = page.evaluate(
            """[...document.querySelectorAll('.cr[id]')].map(el => ({
                 id: el.id,
                 w: el.offsetWidth, h: el.offsetHeight,
                 name: el.dataset.out || `${el.id}_${el.offsetWidth}x${el.offsetHeight}`,
               }))"""
        )
        if not creatives:
            sys.exit("no .cr[id] elements found in creatives.html")

        for c in creatives:
            tmp = out / f"_tmp_{c['id']}.png"
            # سلکتور خصیصه‌ای — id عددی هم امن است
            page.locator(f'[id="{c["id"]}"]').screenshot(path=str(tmp))
            img = Image.open(tmp).convert("RGB")
            img = img.resize((c["w"], c["h"]), Image.LANCZOS)
            dst = out / f"{c['name']}.png"
            img.save(dst)
            tmp.unlink()
            print(f"PNG  {dst.name}  {c['w']}x{c['h']}  {dst.stat().st_size // 1024}KB")
        browser.close()


if __name__ == "__main__":
    main()
