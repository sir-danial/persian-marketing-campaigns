# Promotional SMS Bank — بانک پیامک تبلیغاتی

A curated, counted, regenerable pool of campaign SMS texts. The bank is **generated**:
message data lives in a Python script (single source of truth), the Markdown file is
its output — never hand-edit the output.

## Segment counting (the economics of every message)

- Persian SMS uses Unicode (UCS-2) mode. **Every character = 1 unit**: letters, spaces,
  ZWNJ (نیم‌فاصله), Latin letters, punctuation — all count.
- **Emoji = 2 units** and break naive counting → **ban emoji entirely** in SMS.
  (Bonus: with no emoji, Python `len()` is an exact counter.)
- Thresholds are **panel-specific** — confirm with the user's SMS panel. Source
  project's panel: **≤۶۴ chars = ۱ پیامک، ≤۱۳۴ = ۲ پیامک** (the UCS-2 standard is
  70/134; some panels reserve room for footers, hence 64).
- Opt-out «لغوN» is legally required in Iran and usually auto-appended by the panel.
  If YOU must append it, reserve ~۶ chars — it can flip a 1-segment message to 2.
- A URL costs ~۱۵ chars. If the panel sender line (سرخط) already shows the domain,
  drop the link from the body and reclaim the space.

**Cost rule of thumb: default to 1-segment messages (≤ threshold); allow 2 segments
only when the offer justifies double cost (keep a small «نمونه‌های کامل» category).**

## Category taxonomy (funnel-staged — adapt names to the product)

| # | دسته | نقش |
|---|---|---|
| ۱ | معرفی برند / عمومی | آگاهی، ترافیک عمومی |
| ۲ | قلاب رایگان (سرویس مجانی محصول) | ⭐ قوی‌ترین ورودی قیف — روی «رایگان» تأکید کن |
| ۳..N | یک دسته به‌ازای هر فیچر مهم | با اصطلاح واقعی همان فیچر؛ فیچرهای تحلیلی + دیسکلیمر |
| — | اشتراک و تخفیف | تبدیل کاربر رایگان به مشترک (`[کد]` جایگزین شود) |
| — | ثبت‌نام و هدیه | پیشنهاد هدیهٔ ثبت‌نام (مثلاً ۳ روز رایگان) |
| — | بازگشتی (Win-back) | منقضی‌ها/غیرفعال‌ها؛ لحن گرم، بدون سرزنش |
| — | مناسبتی / فصلی | نوروز، یلدا، پایان سال مالی، رمضان |
| — | رویداد بازار (Trigger) | ارسال در همان روز رویداد؛ حس فوریت |
| — | آموزشی / محتوا | جذب تازه‌کارها با ارزش رایگان |
| — | نمونه‌های کامل (۲ پیامکی) | پیام‌های پرمحتوا برای پیشنهادهای مهم |

Each message row targets a named audience (تازه‌کار، نوسان‌گیر، کاربر منقضی، …).

## Message formula

```
[قلاب/منفعت — اغلب یک پرسش] + [فعل CTA] + [لینک یا آیدی بات]
```

مثال: «قیمت از دستت درمی‌رود؟ هشدار رایگان بگذار example.ir» ‹۵۲› = ۱ پیامک ✓

Rules: Persian digits; no explicit kasre; correct ZWNJ; the feature's real UI words;
honest tone (تحلیل ماشینی نه توصیه، تخمین نه تضمین); placeholders (`LINK`, `BOT`,
`[کد]`) filled before sending.

## Generator pattern (`scripts/build_sms_bank.py` is a working skeleton)

- `DATA = [(category, intent_note, [(audience, text), …]), …]` in Python.
- Script counts `len(text)`, buckets 1/2/3+ segments (3+ = ⚠️), converts digits to
  Persian, replaces `|` with «،» so table cells never break (avoid `|` in message
  text), renders Markdown tables (هدف | متن | # | پیامک), inserts a totals line,
  prints `total= 1SMS= 2SMS= over=`.
- Workflow: edit DATA → rerun → **confirm `over=0`** → review the regenerated file.
  Regeneration is deterministic (unchanged DATA ⇒ byte-identical output).

## Send discipline (research-backed — see research.md)

- Landing link mirrors the SMS promise exactly (message match) and carries
  `?utm_source=sms`.
- Iranian click data: best windows **۲۱:۰۰–۲۳:۰۰**, best days **یکشنبه و چهارشنبه**.
- One offer per SMS; the shorter and plainer the message, the better it performs.
