# Slipstream — news reader and native ads / batch 3

Built **23 October 2026**, through Figwright in **Slipstream Initials - (Refreshed 01 | Team File)** → **Final Designs/Systems**. The routed session confirms the file/page title; no file key is returned, so no guessed URL is provided.

Find **11 / NEWS & NATIVE ADS — Batch 3 review**, at **x=15700, y=-2050**, below the calendar states. The original screens and previous batches were preserved.

## Delivered

| Item | Figma node |
|---|---|
| Original Slipstream guide reader | `52:3178` |
| Source-link post / attributed summary | `52:3179` |
| Feed placement example | `52:3180` |
| Full-media native-ad master | `52:3400` |
| Compact native-ad master | `52:3401` |

The reader uses **Inter 16 / 24**, added as one local Reader style. Headings remain Manrope, and the existing local colours, red selected-tab shading, header artwork, vector logo and shared News navigation are reused. Only text styles required for reading were added.

The source-post route is an attributed **link summary**, not a fabricated social post or copied publisher article. It has an original editable schedule graphic, a Slipstream summary and a clear publisher link. Social reposting remains conditional on an approved feed and content rights.

Both ad masters expose **Headline, Body, Advertiser and CTA label** properties. Their content uses auto layout and flexible text height. The feed uses a full-media component instance inside an auto-layout editorial list. Its simplified list is a placement example; the current main News page is untouched.

## Content and imagery

The guide is original Slipstream prose based on the [official US timetable](https://www.formula1.com/en/latest/article/formula-1-msc-cruises-united-states-grand-prix-2026.2u6li2pzNhPzL3TSYaagrm), accessed 23 Oct 2026. It explicitly uses London time: Friday/Saturday BST and Sunday GMT. Times are a static design snapshot and may change. No full third-party article, invented quote or social engagement count is reproduced.

Austin imagery reuses the existing AI circuit concept, visibly captioned **Venue concept · AI illustration**. It is not presented as a verified venue photograph. No new image generation or downloads were needed. Header/flag/logo provenance remains in the existing asset registers.

The two additional explainer cards are editorial draft examples; their full articles are outside this batch. **Weekend Journal · Demo** is fictional illustrative ad creative, with an original native-vector mock media graphic. No advertiser relationship, inventory, revenue or live campaign is implied.

## Ad handoff — important implementation details

- Attribution is **28 × 20 design units**. Google requires a visible Ad/Advertisement/Sponsored badge of at least 15px in each dimension. Each design reserves **32 × 32** at the top right for the SDK's AdChoices overlay. The illustrated info symbol is only a design placeholder; replace it with the SDK overlay, rather than recreating it. [Google native elements](https://support.google.com/admob/answer/6239795?hl=en-GB).
- Full-media uses **322 × 181.125**, a 16:9 media area. Render real supplied main media through the SDK MediaView and preserve its aspect ratio. Compact uses an advertiser icon and omits main video. Required supplied elements and text must remain legible; test longer assets and avoid premature truncation. Do not place the click handler on card/background whitespace. [Native advanced requirements](https://support.google.com/admob/answer/6329638).
- Native Flutter templates offer limited styling; a close match to these custom layouts may require Android/iOS platform-specific layout code. Use the selected SDK's asset registration, consent eligibility, view lifecycle and click/impression handling. These are design targets, not an implemented AdMob integration. [Flutter implementation options](https://developers.google.com/admob/flutter/native).
- Use dedicated test ads while developing and validating. No live ad interactions are configured in this prototype. [Flutter test-ad guidance](https://developers.google.com/admob/flutter/native/templates).

Initial placement is a **hypothesis**: one full native ad after three useful editorial cards. The compact pattern is an alternative, not a second adjacent ad. Test story engagement, session retention and actual ad revenue. On no-fill or ineligible consent, remove/collapse the entire slot so the editorial list continues. No forced interstitial at story open is included.

## Prototype and checks

Configured and structurally checked:

- Feed guide → reader.
- Feed source update → source-link view.
- Source view → original Slipstream guide.
- Reader race card → existing upcoming race detail.
- Back actions and external publisher links.

Save, Share, Saved-tab and the two extra explainer articles remain visual controls for their later flows. Demo ad CTA and AdChoices have no live actions. No live device/backend test or SDK policy-compliance certification is claimed.

The audit found **6,164 pre-existing nodes unchanged**, including child order and node attributes. No visible new text overflows its immediate container. Ad badge, media ratio, reserved control sizes and reader typography were checked. Detailed results and component APIs are in `figma-state.json`.

## Files and next step

`previews/` holds 2× PNGs and a 1× annotated overview. `exports/` holds native vector PDFs. **Slipstream-News-Ads-Review-Batch-3.pdf** combines a review cover with the five views. `content-model.json` separates original copy, sources and demo content. `layout-spec.json` preserves the initial drafting geometry; Figma's final auto-layout measurements and IDs take precedence.

**Next: Step 4** — wallpaper gallery/preview, all-time records and saved/favourite/settings/support routes. Production SDK integration and final edge-state/handoff checks remain later work.

