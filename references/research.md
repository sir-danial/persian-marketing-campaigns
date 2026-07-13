# Conversion Research — evidence behind the rules (2024–2026)

Findings gathered for the source project's campaign work; cite these when the user
asks *why*. Priorities: MUST → SHOULD → NICE.

## MUST-DO

1. **1:1 message match per campaign.** The ad/SMS promise must be repeated (or directly
   bridged) in the landing h1; the "relevance gap" is the #1 cause of underperforming
   pages — a matched-message test showed a **66% conversion lift**
   (KlientBoost message-match study; atticusli.com). For native-ad cold clicks the
   headline must *bridge* the ad's curiosity hook, not restate the brand.
2. **One offer, one CTA, no nav leaks.** Single-CTA pages convert **13.5% vs 10.5%**
   for 3+ CTAs; multiple offers can cut conversion up to 266%; removing the navbar
   alone doubled conversions at VWO/Yuppiechef, +28% demos at HubSpot
   (Unbounce data via foundrycro.com; seedprod.com; CXL).
3. **Mobile above-the-fold order:** matched h1 → one-line concrete subhead → primary
   CTA → one trust line. 57% of viewing time is above the fold; in finance, mobile
   converts **27.8% better** than desktop (11.5% vs 9%) — design phone-first
   (landingpageflow.com; Unbounce Finance Benchmark).
4. **Sticky bottom CTA bar on mobile + repeated CTA per section**, all pointing at the
   same single action (landingpageflow.com; OptinMonster).
5. **Short and simple: ~195–715 words, 5th–7th-grade reading level.** Simplest copy
   converted **18.1% vs 7.1%** for "professional" copy; free/low-risk offers sit at
   the short end (Unbounce Conversion Benchmark Report, finance vertical).
6. **Speed <2s LCP on 4G.** 1→3s load = +32% bounce; each extra mobile second ≈ +8.3%
   bounce; a 0.1s improvement lifted conversions up to 10.1% (Google/Think;
   huckabuy.com). Practical: inline critical CSS, no JS/CSS frameworks, no external
   images, self-hosted fonts.
7. **CTA wording = outcome, not action.** Specific/personalized CTAs convert ~42%
   better than generic (HubSpot). When signup lives on a separate page, treat the
   landing CTA as a **breadcrumb micro-commitment** — multi-step flows beat
   single-step for signup asks (+214%, +74% CR / −51% CPA cases; KlientBoost,
   Unbounce breadcrumb technique). Keep the register form ≤3 fields (phone+OTP is
   ideal).

## SHOULD-DO

8. **eNamad near the hero/CTA, not only the footer.** >90% of Iranian users check
   eNamad before transacting (Iran E-Commerce Development Center via see5.net —
   directionally reliable, precision unverified); moving a regulator badge
   footer→hero lifted a broker page 2.1%→3.4% (designrevision.com). eNamad renders
   only on its registered domain.
9. **Quantified, TRUE social proof.** Specific numbers beat adjectives; specific
   testimonials +34% (designrevision.com; flint.com). Never invent numbers — use the
   product's real stats.
10. **No guaranteed-return promises + short honest disclaimer.** Iranian users are
    highly skeptical of financial claims; compliance-style *specificity* («بر پایهٔ
    ۱۲ اندیکاتور», not «سود تضمینی») converts better anyway (wsa.design;
    ballisticdesignstudio.com).
11. **SMS timing (Iran):** peak click windows **21:00–23:00**, best days
    **یکشنبه/چهارشنبه**; SMS CTR can reach double digits; the landing must mirror the
    SMS text exactly (signalads.com; Infobip).

## NICE-TO-HAVE

12. Distinct `utm_source` per channel + funnel tracking; message-match testing is
    iterative — pair per-creative click reports with per-landing signup counts.
13. **Mini-FAQ answering 3 objections** mid-page (رایگان است؟ داده از کجا؟ لغو/توصیه؟) —
    objection handling is what earns longer pages their length (apexure.com).
14. A/B the sticky-bar text (offer-restating vs urgency) — high-traffic real estate
    (fermatcommerce.com).
15. Rotate/refresh ad creatives regularly against banner blindness; keep 3 copy
    variants per set for A/B rotation. (~7–10 days is an industry heuristic, not a
    cited study — the source project's mechanism was variant pools + rotating sets.)

## Iran-specific gaps (state honestly)

No published Yektanet-audience conversion data exists — treat native clicks as
low-intent cold traffic (bridge headline + free offer). Panel SMS thresholds vary by
provider (64 vs the UCS-2-standard 70 for the first segment) — always confirm.
