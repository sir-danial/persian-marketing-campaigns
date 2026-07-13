#!/usr/bin/env python3
"""SMS bank generator — skeleton. Edit DATA (single source of truth), run, and the
Markdown bank is regenerated deterministically. NEVER hand-edit the output file.

Usage:  python build_sms_bank.py [output.md]

Rules encoded here (see references/sms.md):
  - thresholds are PANEL-SPECIFIC — set THRESH_1/THRESH_2 to your panel's numbers
    (UCS-2 standard: 70/134; some Iranian panels: 64/134)
  - no emoji (an emoji = 2 UTF-16 units, which also breaks len() as a counter)
  - every char counts: spaces, ZWNJ (نیم‌فاصله), Latin letters
  - after every edit: rerun and confirm stdout shows over=0
"""
import pathlib
import sys

# ===== panel config — confirm with the user's SMS panel =====
THRESH_1 = 64    # ≤ این = ۱ پیامک
THRESH_2 = 134   # ≤ این = ۲ پیامک

# ===== placeholders — fill with the real values before any send =====
LINK = "example.ir"
BOT = "@ExampleBot"

# ===== the bank: (category title, intent note, [(audience, text), ...]) =====
# متن‌ها نمونه‌اند — با پیشنهادهای واقعی محصول جایگزین کن. فرمول: قلاب + CTA + لینک/بات
DATA = [
    ("معرفی برند / عمومی", "آگاهی و ترافیک عمومی — یک جمله، یک وعده، لینک.", [
        ("عمومی", f"همهٔ بازارها را یک‌جا ببین؛ رایگان شروع کن {LINK}"),
        ("عمومی", f"تحلیل ساده و فارسی بازار، همین حالا {LINK}"),
    ]),
    ("قلاب رایگان", "قوی‌ترین ورودی قیف — روی «رایگان» تأکید کن.", [
        ("تازه‌کار", f"سرویس رایگان ما را امتحان کن، بدون پرداخت {LINK}"),
    ]),
    ("نمونهٔ کامل (۲ پیامکی)", "فقط وقتی پیشنهاد هزینهٔ دوبرابر را توجیه می‌کند.", [
        ("کاربر رایگان", "متن بلندتر و پرمحتواتر که مزیت اصلی را کامل توضیح می‌دهد، "
                          f"با پیشنهاد مشخص و مهلت روشن؛ همین حالا شروع کن {LINK}"),
    ]),
]

FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(n) -> str:
    return str(n).translate(FA)


def bucket(n: int) -> str:
    if n <= THRESH_1:
        return "۱ پیامک"
    if n <= THRESH_2:
        return "۲ پیامک"
    return "۳ پیامک+ ⚠️"


def main() -> None:
    out_path = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sms-bank.md")
    total = one = two = over = 0
    lines = [
        "# بانک پیامک تبلیغاتی",
        "",
        "## قاعدهٔ شمارش (طبق پنل)",
        f"- تا {fa(THRESH_1)} نویسه = ۱ پیامک؛ تا {fa(THRESH_2)} = ۲ پیامک؛ ایموجی ممنوع (۲ واحد).",
        "- فاصله، نیم‌فاصله و حروف لاتین هرکدام ۱ واحدند.",
        "",
        "## نکته‌های اجرایی",
        "- «لغو» قانونی معمولاً توسط پنل خودکار اضافه می‌شود؛ اگر دستی می‌گذاری ~۶ نویسه رزرو کن.",
        f"- لینک ~۱۵ نویسه می‌گیرد؛ اگر سرخط دامنه را نشان می‌دهد، از متن حذفش کن.",
        f"- جای‌گذاری‌ها را قبل از ارسال پر کن: لینک {LINK}، بات {BOT}.",
        "- لینک لندینگ هر پیامک `?utm_source=sms` بگیرد (انتساب قیف).",
        "",
    ]
    for i, (title, note, msgs) in enumerate(DATA, 1):
        lines += [f"## {fa(i)}) {title}", f"*{note}*", "",
                  "| هدف | متن | # | پیامک |", "|---|---|---|---|"]
        for aud, text in msgs:
            n = len(text)
            b = bucket(n)
            total += 1
            one += b.startswith("۱")
            two += b.startswith("۲")
            over += b.startswith("۳")
            lines.append(f"| {aud} | {text.replace('|', '،')} | {fa(n)} | {b} |")
        lines.append("")
    lines.insert(1, f"\nجمع: {fa(total)} پیامک — {fa(one)} تک‌پیامکی، {fa(two)} دوپیامکی."
                    + (f" ⚠️ {fa(over)} خارج از سقف!" if over else ""))
    out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out_path}  total={total} 1SMS={one} 2SMS={two} over={over}")
    if over:
        print("⚠️ over>0 — کوتاه‌شان کن و دوباره اجرا کن")


if __name__ == "__main__":
    main()
