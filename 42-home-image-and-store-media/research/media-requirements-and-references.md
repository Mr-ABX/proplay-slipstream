# Slipstream store media — requirements and reference brief

Checked **27 October 2026** using official Apple/Google sources and public product listings. These are review designs, not an account-level submission audit.

## Export plan

| Asset | Recommended working export |
|---|---|
| Apple iPhone primary screenshot set | **1206 × 2622 px**, portrait |
| Apple large-display alternate | **1320 × 2868 px**, portrait |
| Google Play phone screenshots | **1080 × 1920 px**, portrait; design six |
| Google Play feature graphic | **1024 × 500 px** |
| Google Play listing icon | **512 × 512 px**, 32-bit PNG, sRGB, maximum 1024 KB |
| Apple icon source design | **1024 × 1024 px**; developer prepares the supported platform appearances/build asset |

**Apple:** The live required-device summary now names iPhone Dynamic Island **medium display**, accepting 1179×2556 or 1206×2622. The large-display section still accepts 1260×2736, 1290×2796 and 1320×2868. Search-cached results used older “6.9-inch required” wording; follow the live table and the account’s actual upload slots. Apple permits 1–10 JPEG/JPG/PNG screenshots and no alpha/transparency. Add iPad media only if iPad is supported; its required summary names 13-inch. [Current screenshot specifications](https://developer.apple.com/help/app-store-connect/reference/app-information/screenshot-specifications/).

**Google Play:** Publishing requires at least two screenshots across supported device types; up to eight per type are supported. Screenshot files: JPEG or 24-bit PNG, no alpha, dimensions 320–3840 px, long edge no more than twice the short edge. For recommended-app formats, provide at least four portrait 1080×1920 (or landscape 1920×1080) images. Feature graphics use JPEG/24-bit PNG without alpha. Prioritise actual UI in the first three images; Google recommends captions within 20% of the image, no installation CTA, ranking/testimonial/price claims or busy backgrounds. [Preview asset rules](https://support.google.com/googleplay/android-developer/answer/9866151?hl=en).

Google applies icon rounding and exterior shadow itself: export the full square without baked corner masking or exterior shadow. Prefer an opaque brand background. [Google icon specification](https://developer.android.com/distribute/google-play/resources/icon-design-specifications). Apple’s current icon guidance uses a 1024-square layout and layered platform appearances; a flat review export is not the whole app-build asset. [Apple icon guidance](https://developer.apple.com/design/human-interface-guidelines/app-icons).

## Accuracy and platform differences

Apple requires screenshots to show the app in use, rather than only title/splash art; explanatory overlays are permitted. Its metadata must reflect real functionality, and Apple media should not contain Android/Google Play imagery. Secure image/logo rights and use fictional personal data. [Apple review rules 2.3.3, 2.3.9–10](https://developer.apple.com/app-store/review/guidelines/).

Use actual iOS UI for Apple and actual Android UI for Play. **Current Figma compositions are design concepts**, not real device captures or submission-ready proof. Before upload, replace screen inserts with captures of the shipped build and verify every feature, statistic, date and content right. Do not invent availability, ratings, downloads, “official” status or live telemetry. Keep generation optional: at most four images per the user; native backgrounds/phone frames keep the original UI exact.

## References and proposed sequence

Read [Formula Dream’s Play listing](https://play.google.com/store/apps/details?id=com.formuladream.formuladream), [Digisaint Purple Sector’s Play listing](https://play.google.com/store/apps/details?id=com.purplesectorclub), [official F1’s listing](https://play.google.com/store/apps/details?id=com.softpauer.f1timingapp2014.basic) and [Flighty’s App Store page](https://apps.apple.com/us/app/flighty-live-flight-tracker/id1358823008). Their listed feature groups suggest a task-led sequence; this is our design inference, not conversion evidence.

Propose: **Home promise → race schedule → drivers → constructors → stories → personalisation/themes**. Use one short benefit per image and a large truthful app crop. Retain Slipstream red, charcoal and silver, with Manrope/Inter unless a new brand typeface is approved beyond the comparison.

Access limit: listing text and screenshot-gallery links were accessible; direct CDN screenshot files returned cache misses, so no claim is made that their rendered raster layouts were fully audited. No competitor artwork should be copied.

