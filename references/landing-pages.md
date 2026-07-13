# Campaign Landing Pages — لندینگ اختصاصی هر کمپین

One landing per campaign angle, all served by **one template + a content registry**.
Editing copy never touches HTML; adding a campaign = adding a registry entry + one
mockup partial. Battle-tested at `/lp/<slug>/` on the source project (Django), but the
pattern is framework-agnostic (registry = dict/JSON; template = any server-rendered or
SSG page).

## Registry — one entry per campaign

| Field | Purpose |
|---|---|
| `accent` | ONE hex that re-skins the whole page (CSS var `--ac` + `color-mix()` tints: badge, glow, icons, FAQ marker, final-CTA border) |
| `seo_title`, `seo_desc` | `<title>`/meta/og |
| `badge` | positioning pill above h1 («همیشه رایگان»، «۵۲ رمزارز · فارسی») |
| `h1` | **the exact ad hook** of this campaign (message match), with an `<em>` highlight — raw HTML: render unescaped (Django: `mark_safe`/`|safe`; other stacks: their raw-HTML equivalent) and never put user input in it |
| `lead` | one-sentence benefit subheadline (≤ ~44ch) |
| `cta` | outcome-worded button label, reused verbatim in hero + final + sticky bar |
| `target` | the service deep-link this campaign sells (`/tablokhani/`) or an external URL |
| `external` | optional: primary CTA links out (`target=_blank`), auth demoted to secondary |
| `secondary_cta` | optional (label, url) for external campaigns |
| `gift` | optional animated pill on the CTA («🎁 ۳ روز اشتراک کامل هدیه») |
| `benefits` | exactly **3** × (icon, title, desc) — icons are inline-SVG strings, also rendered unescaped |
| `faq` | exactly **3** × (q, a) — the standing objections, shared answer constants |
| `disclaimer` | shared honesty constant for analytical/predictive services; `""` for free tools |

Ready-to-use canonical disclaimer (keep it ONE shared string across all analytical
campaigns): «خروجی‌ها تحلیل ماشینی و جنبهٔ اطلاع‌رسانی دارند؛ توصیهٔ خرید یا فروش
نیستند و مسئولیت تصمیم با خود شماست.»

Derived at request time: `register_url = <your signup route>?next=<urlencoded target>`
(source project: `/accounts/register/`), `login_url` likewise, `mockup_template` by
slug naming convention. Unknown slug → 404.

## Section order (fixed — each item earns its place)

1. **Minimal nav** — brand + ورود/ثبت‌نام only. No menu links: the only exits are conversions.
   (If the user insists on the site's full header, keep it minimal like the home page.)
2. **Hero** — badge → h1 (message match) → lead → ONE primary CTA (+gift pill)
   → friction-killer microcopy («بدون کارت بانکی، کمتر از یک دقیقه»)
   → tiny login hint for returning users.
3. **Trust row** — 3 checkmark items, real claims only (اینماد، «۳۰+ ابزار»، «۴ سرویس رایگان»).
4. **Service mockup** — pure HTML/CSS fake of the product inside a browser-chrome card
   (dots + domain title bar) with an accent radial glow. Show, don't tell.
5. **3 benefit cards** («چرا به کارت می‌آید؟»).
6. **3-question FAQ** («سه سوال رایج») — answer objections: رایگان است؟ داده از کجا؟
   توصیه است؟ Not more copy — answers.
7. **Final CTA card** — same CTA again; the disclaimer is the last text inside it.
8. **Footer** (shared site footer is fine — it sits below the final CTA).
9. **Sticky mobile CTA bar** (see below).

Word budget for the whole page: **~۲۰۰–۷۰۰ words**, simple reading level.

## The `?next=` deep-link pattern (the conversion multiplier)

Register/login CTAs carry `?next=<urlencoded target>` so that after the full auth flow
(register → OTP → login) the user lands **inside the exact feature the ad promised** —
not on a generic dashboard.

Implementation requirements (framework-agnostic):
- The auth flow must read `next` from GET (then POST), and **every hop must re-carry
  it** (redirects to OTP pages, form actions).
- Cheapest way to survive a POST: the form posts to the same URL with no `action`
  attribute — the querystring (and `next`) is preserved.
- **Open-redirect defense is mandatory**: only allow same-host relative paths
  (Django: `url_has_allowed_host_and_scheme`; elsewhere: reject absolute URLs and
  schemes, require leading `/`). Fall back to a safe default.
- Authed visitors: CTA href = `target` directly (skip auth entirely).
- External campaigns (e.g. a Telegram bot): no `next` — primary CTA is the outbound link.

## Sticky mobile CTA bar

`position:fixed` bottom, shown only ≤640px, padding includes
`env(safe-area-inset-bottom)`, starts `translateY(110%)`. An IntersectionObserver on
the hero CTA toggles `.show` only when the hero CTA scrolls out of view — **two CTAs
are never visible at once**. No-IO fallback: always show. Same href logic as hero.

## HTML/CSS service mockups (instead of screenshots)

- One self-contained partial per campaign: own `<style>` + markup, class names scoped
  under a unique 3-letter prefix (`.mka`, `.mkd`, …) — zero-tooling scoping in a global
  style scope. `aria-hidden="true"` on the frame.
- Pure HTML/CSS + inline SVG (sparklines, fan charts, donuts via `conic-gradient`).
  No JS, no images → sharp at any DPI, never stale, nothing to load.
- RTL inherited; `direction:ltr` only on chart/bar containers; numbers in Persian
  digits with Persian separators (۹۲٬۶۰۰ ▲ ۰٫۳٪).
- Honesty: predictive/analytical mockups carry a dashed «نمونه» tag
  («نمودار نمونه — تخمین آماری، نه تضمین»).
- Animations subtle and guarded by `prefers-reduced-motion`.

## Performance & robustness rules

- Zero frameworks; all CSS in ONE inline `<style>`; only self-hosted font woff2 +
  favicon as network assets; every icon/chart is inline SVG.
- Fonts on landing pages: `font-display:swap` (speed/LCP first — `block` is only for
  the creative screenshot pipeline).
- `letter-spacing:0` globally (Persian).
- **`overflow-x:clip` (not `hidden`) on BOTH `html` and `body`** — contains
  negative-inset decorative glows without creating a scroll container (which would
  break `position:sticky` nav) and blocks programmatic horizontal scroll.
- Reveal-on-scroll is progressive enhancement: inline script stamps `.js` on `<html>`;
  `.rv` elements are hidden only under `.js` — no-JS visitors see everything.
- Verify on a 390px viewport: no horizontal overflow (`document.documentElement.scrollWidth`
  == viewport width), sticky bar behavior, full-page screenshot both themes if themed.

## Attribution

No per-page tracking code needed if the site logs visits by path — the campaign link's
`utm_source` (yektanet/sms/…) is the channel; the landing path `/lp/<slug>/` is the
campaign. Keep the mapping table (creative set → landing URL → utm) in the marketing
docs so panel setup is copy-paste.
