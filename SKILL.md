---
name: persian-marketing-campaigns
description: Build Persian-market (Iran) digital campaign assets end-to-end — Yektanet native/banner creative sets (exact-size PNG + sub-1MB looping GIF render pipeline), promotional SMS banks with panel-accurate segment counting, and high-converting campaign landing pages (1:1 message match, single outcome CTA, ?next= deep-link signup). Use when the user asks for کمپین تبلیغاتی، بنر/خلاقیت یکتانت، پیامک تبلیغاتی یا انبوه، بانک پیامک، لندینگ کمپین، ad creatives, banner ads, SMS marketing, campaign landing pages, or a marketing funnel for an Iranian product.
---

# Persian Marketing Campaign Kit — یکتانت · پیامک · لندینگ

You are building campaign assets for an Iranian/Persian-language product. This skill
covers three asset types that work as one funnel, plus the evidence-backed principles
they share. All three were battle-tested on a production fintech site (bazaarbasheh.ir).

## References — read the one matching the task

- `references/creatives.md` — Yektanet (native-ad network) creative sets: sizes, copy rules, HTML/CSS→PNG→GIF pipeline
- `references/sms.md` — promotional SMS bank: segment counting, 15-category taxonomy, generator pattern
- `references/landing-pages.md` — campaign landing pages: registry+template architecture, ?next= deep-link, section order
- `references/research.md` — conversion research with sources (why each rule exists; cite when the user asks "why")
- `scripts/` — runnable render pipeline (PNG / animated HTML / GIF), review-gallery builder, SMS bank generator skeleton
- `assets/creatives-template.html` — starter creative sheet wired to the scripts' conventions

## Step 0 — project config (collect before producing anything)

Ask the user (or find in the repo) and keep consistent across ALL assets:

| Config | Example (source project) |
|---|---|
| Brand name + accent/bg colors | «بازار باشه!» — `#00E676` on navy `#0B2240` |
| Font (woff2 paths or data-URIs) | Vazir |
| Domain + landing URL scheme | `bazaarbasheh.ir` → `/lp/<slug>/` |
| Feature terminology (the UI's real words) | دیدبان، تابلوخوانی، سبدچین — never synonyms |
| Funnel roles: free hooks vs paid conversion vs awareness | alerts=free hook, analysis=conversion, dollar=awareness |
| Attribution convention | `?utm_source=yektanet` / `?utm_source=sms` per channel |
| Conversion tag (signup KPI) | Yektanet conversion tag id, installed site-wide |
| SMS panel thresholds | this panel: ≤۶۴=۱ پیامک، ≤۱۳۴=۲ (panel-specific — confirm!) |
| True citable stats | «۳۰+ ابزار»، «۵۲ رمزارز» — NEVER invent numbers |

## Universal principles (every asset, every channel)

1. **Funnel staging.** Free offers are the top-of-funnel hooks (cheapest signups);
   paid features are conversion campaigns; predictive/analytical claims get a cautious,
   data-driven tone. Decide each campaign's role before writing a word.
2. **Message match 1:1.** The ad's hook, the SMS's promise, and the landing h1 must be
   the same sentence (or a direct bridge). Highest-leverage single rule (research: up to
   ~66% CR difference).
3. **One goal, one CTA.** Exactly one action per asset, worded as the user's outcome
   («نمادت را تحلیل کن»), not the mechanism («ثبت‌نام»). Repeat the same CTA text
   everywhere on the page/asset.
4. **Trust-first & honest.** «رایگان» up front when true; official data sources named;
   analytical/predictive features carry a disclaimer («تحلیل ماشینی است، نه توصیه» /
   «تخمین، نه تضمین»); sample UIs labeled «نمونه»; only verifiable stats.
   Iranian users are highly skeptical of financial promises — honesty converts better.
5. **Persian typography (hard rules).** Persian digits ۰-۹, no explicit kasre (ـِ),
   correct ZWNJ (می‌شود نه می شود), `letter-spacing:0` in all CSS (Persian script breaks
   otherwise), ی/ک Persian glyphs, `dir="rtl"`.
6. **Blink test.** Eye path in <1s: logo → headline → visual → button. One headline,
   one CTA per creative.
7. **Attribution on every link.** Campaign URLs always carry `utm_source=<channel>` so
   the funnel (visit → signup → purchase) is measurable per channel.

## Task workflows

### «بنر/خلاقیت یکتانت بساز» → references/creatives.md
One folder per campaign angle: `creatives.html` (pure HTML/CSS source) + `copy.md`
(3-variant A/B ad texts, ≤۹۰ chars) → run `scripts/render_creatives.py` (exact-size
PNGs) → `scripts/make_animated.py` → `scripts/render_gif.py` (looping GIFs < 1MB).
Start from `assets/creatives-template.html`.

### «پیامک تبلیغاتی بنویس» → references/sms.md
Build a generated Markdown bank (never hand-edit output): categories staged along the
funnel, every message counted against the panel's segment thresholds, no emoji,
hook + CTA + link formula. Skeleton: `scripts/build_sms_bank.py`.

### «لندینگ کمپین بساز» → references/landing-pages.md
One template + a content registry (one entry per campaign): message-matched h1, single
outcome CTA carrying `?next=<service>` so post-signup lands inside the promised
feature, HTML/CSS service mockup, 3 benefits, 3-objection FAQ, sticky mobile CTA.

### Full funnel («کمپین کامل راه بنداز»)
Order: config → funnel map (which features, which roles) → landing pages → creatives
(hooks and LP h1s must match — keep them in one aggregate `COPY-BANK.md`) → SMS bank
→ wire utm + conversion tag → review gallery (`scripts/build_gallery.py`).

## Verification (do not skip)

- Creatives: every GIF < 1MB; PNGs exact ad dimensions; Persian text sharp (rendered
  via system Chrome, `document.fonts.ready` awaited); animation only on button/dot.
- SMS: generator prints `over=0`; spot-check counts; no emoji; placeholders filled.
- Landing: mobile 390px viewport — no horizontal scroll, sticky bar appears only after
  hero CTA leaves view, `?next=` survives the full auth flow, disclaimer present on
  analytical services. Screenshot mobile + desktop before shipping.
- Copy (all assets): run the Persian hard rules from principle 5 as a checklist.
