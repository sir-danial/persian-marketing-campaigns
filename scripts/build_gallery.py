#!/usr/bin/env python3
"""Build one RTL review gallery (index.html) from every <root>/<set>/out/ folder.

Usage:  python build_gallery.py <marketing-root> [page-title]

- auto-discovers every subfolder that has an out/ directory
- for a given file stem, prefers .gif over .png (GIFs get a «متحرک» badge)
- sorts creatives by the standard size order (parsed from the _WxH filename tail);
  unknown sizes go last
- writes <marketing-root>/index.html — open in a browser to review everything
"""
import pathlib
import re
import sys

SIZE_ORDER = ["600x400", "970x250", "728x90", "468x60", "300x250", "300x100", "120x600"]
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def size_key(name: str) -> tuple[int, str]:
    m = re.search(r"_(\d+x\d+)$", name)
    size = m.group(1) if m else ""
    return (SIZE_ORDER.index(size) if size in SIZE_ORDER else len(SIZE_ORDER), name)


def main() -> None:
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    title = sys.argv[2] if len(sys.argv) > 2 else "گالری خلاقیت‌های کمپین"

    sections = []
    for folder in sorted(root.iterdir()):
        out = folder / "out"
        if not out.is_dir():
            continue
        best = {}  # stem -> path (gif wins over png)
        for f in sorted(out.iterdir()):
            if f.suffix.lower() not in (".png", ".gif"):
                continue
            if f.stem not in best or f.suffix.lower() == ".gif":
                best[f.stem] = f
        if not best:
            continue
        cards = []
        for stem in sorted(best, key=size_key):
            f = best[stem]
            m = re.search(r"_(\d+)x(\d+)$", stem)
            w = min(int(m.group(1)), 485) if m else 485
            size_fa = f"{m.group(1)}×{m.group(2)}".translate(FA) if m else ""
            badge = '<span class="b">متحرک</span>' if f.suffix.lower() == ".gif" else ""
            rel = f.relative_to(root).as_posix()
            cards.append(
                f'<figure><img src="{rel}" style="width:{w}px" loading="lazy" alt="">'
                f"<figcaption>{stem} {size_fa} {badge}</figcaption></figure>"
            )
        sections.append(f"<section><h2>{folder.name}</h2>{''.join(cards)}</section>")

    if not sections:
        sys.exit(f"no <set>/out/ folders with images found under {root}")

    html = f"""<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<title>{title}</title><style>
*{{box-sizing:border-box;letter-spacing:0;}}
body{{font-family:Tahoma,sans-serif;background:#101826;color:#e8eef7;margin:0;padding:28px;}}
h1{{font-size:22px;margin:0 0 24px;}} h2{{font-size:17px;margin:34px 0 12px;color:#9fe8c3;}}
section{{border-top:1px solid #2a3a52;padding-top:8px;}}
figure{{display:inline-block;vertical-align:top;margin:0 0 18px 18px;}}
img{{display:block;max-width:100%;height:auto;border:1px solid #2a3a52;border-radius:8px;}}
figcaption{{font-size:11px;color:#8aa0b8;margin-top:5px;font-family:monospace;direction:ltr;text-align:right;}}
.b{{background:#00E676;color:#06140f;border-radius:99px;padding:1px 8px;font-family:Tahoma;font-weight:700;}}
</style></head><body><h1>{title}</h1>{''.join(sections)}</body></html>"""

    dst = root / "index.html"
    dst.write_text(html, encoding="utf-8")
    print(f"wrote {dst}  ({len(sections)} set)")


if __name__ == "__main__":
    main()
