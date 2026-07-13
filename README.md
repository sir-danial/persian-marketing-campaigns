# persian-marketing-campaigns

A [Claude Code](https://claude.com/claude-code) **skill** for building Persian-market
(Iran) digital campaign assets end-to-end:

- 🎨 **Yektanet creative sets** — native + banner ads at all standard sizes, rendered
  from pure HTML/CSS to exact-size PNGs and **sub-1MB looping GIFs** with a tested
  Playwright pipeline
- 📱 **Promotional SMS banks** — panel-accurate segment counting (Persian/UCS-2),
  funnel-staged category taxonomy, deterministic Markdown generator
- 🎯 **Campaign landing pages** — one-template + content-registry architecture,
  1:1 message match, single outcome CTA, `?next=` deep-link signup, HTML/CSS product
  mockups, sticky mobile CTA
- 📚 **Cited conversion research** — the evidence behind every rule (message match,
  CTA wording, eNamad placement, SMS timing in Iran, …)

Battle-tested on a production fintech site; distilled and generalized so it works for
any brand, any stack, any SMS panel.

## Install

```bash
# personal (all your projects):
git clone https://github.com/sir-danial/persian-marketing-campaigns \
  ~/.claude/skills/persian-marketing-campaigns

# or per-repo (shared with your team via the repo):
git clone https://github.com/sir-danial/persian-marketing-campaigns \
  <your-repo>/.claude/skills/persian-marketing-campaigns
```

Then just ask Claude Code things like «کمپین یکتانت بساز», «پیامک تبلیغاتی بنویس»,
«لندینگ کمپین بساز» — the skill loads automatically.

### Script requirements (only for the render pipeline)

```bash
pip install playwright pillow   # uses your system Chrome (channel="chrome") — no browser download
```

## Layout

```
SKILL.md                       agent entry point: principles, config checklist, routing
references/
  creatives.md                 Yektanet sets: sizes, copy rules, PNG/GIF pipeline
  sms.md                       SMS bank: segment counting, taxonomy, generator pattern
  landing-pages.md             landing architecture: registry, ?next=, mockups
  research.md                  conversion evidence with sources
scripts/
  render_creatives.py          creatives.html → exact-size PNGs (2x + LANCZOS)
  make_animated.py             inject loop-safe CTA/dot animations
  render_gif.py                phase-stepped frames → looping GIF < 1MB
  build_gallery.py             one RTL review page for every set's out/
  build_sms_bank.py            SMS bank generator skeleton
assets/
  creatives-template.html      starter sheet wired to the scripts' conventions
```

## Quick start (creatives)

```bash
mkdir my-campaign && cp assets/creatives-template.html my-campaign/creatives.html
# edit brand vars + copy, then:
python scripts/render_creatives.py my-campaign
python scripts/make_animated.py my-campaign "#00E676"   # your brand hex
python scripts/render_gif.py my-campaign
python scripts/build_gallery.py . "گالری کمپین"
```

---

## فارسی

اسکیل Claude Code برای ساخت سرتاسری دارایی‌های کمپین بازار ایران: ست‌های خلاقیت
یکتانت (PNG دقیق‌سایز + GIF لوپ زیر ۱ مگابایت)، بانک پیامک تبلیغاتی با شمارش دقیق
سگمنت، و لندینگ‌های کمپین با تطابق پیام و ریدایرکت مستقیم به سرویس بعد از ثبت‌نام —
همراه اصول تبدیل مستند با منبع، قواعد تایپوگرافی فارسی (ارقام فارسی، بدون کسرهٔ صریح،
نیم‌فاصله) و اصل صداقت در ادعاهای مالی.

## License

[MIT](LICENSE)
