# Slipstream — Redline design starter
13 October 2026 · Client: ProPlay · Review draft v0.2

[Figma test screens](https://www.figma.com/design/CVfnlk301iQClwylic2qEW?node-id=11-2)
[Component kit](https://www.figma.com/design/CVfnlk301iQClwylic2qEW?node-id=9-15)
[Vector emblem](https://www.figma.com/design/CVfnlk301iQClwylic2qEW?node-id=9-9)

## Delivered
- Supplied white emblem and red background recreated as editable SVG paths and a radial gradient, imported into Figma. This is a manual vector recreation, not a mathematically exact image trace.
- All three supplied original images copied into assets without editing their source files.
- Redline token collection: three primitives and three semantic aliases. Existing spacing, radii, type styles and neutral palette reused. Previous mint proposal preserved.
- Seven component families: Button (four states), Status badge (four), Session row (two), Spoiler card (two), Navigation (four), Premium card (one), Race card (one). Eighteen main component variants total.
- Home, Weekend and Plus offer test layouts. These are editable design screens, not a working app or interactive prototype.

## Recommendation
Use the cinematic red treatment on the app icon, launch artwork and small brand accents. Keep data screens quieter, with strong text contrast and red primary actions. The supplied mark has useful motion but is wide and uses familiar racing visual language. Judge distinctiveness and recognition at actual app-icon sizes before treating it as the final identity.
Home prioritises the next session; Weekend groups local times; catch-up stays hidden until users reveal it. A production spoiler setting must cover notifications and previews too.
Avoid a store, games and social feeds in this first product test.

## Monetization hypothesis
Keep schedules, basic results and standings free. Test paid widget themes, flexible reminder presets and an ad-free option if ads exist. Do not assume these benefits alone justify a subscription. Compare interviews and offer interest before implementing billing; an annual subscription or one-time customization purchase remains a decision to test.
The Plus screen contains no invented price. Replace its concept disclosure with real localized store pricing, billing period, renewal terms and restoration before shipping. Do not publish this mockup as an already available offer.
The founder still needs data permissions, delivery costs and a reliable API identified. Access to a free endpoint does not establish commercial permission.

## Checks and limits
Figma screen readback: 13 component instances, editable text/vector/frame hierarchy, no image-filled nodes, Inter family matches existing product foundations.
Navigation targets are 72 × 48; buttons 52 high. Core palette contrast calculations: white on red 5.03:1; primary text on surface 15.64:1; secondary text on surface 9.35:1.
These palette checks are not a complete accessibility audit. Test screen-reader order, larger text, scrolling, phone safe areas and notification behavior during Flutter implementation.
All race times/countdown/content are labelled illustrative; no live API is connected.
Navigation and CTA behavior are not wired. Flutter source and Code Connect were unavailable; token code names are proposed.
Do not claim the supplied logo has been trademark-cleared. No legal ownership conclusion was made.

## Next user test
Ask five fans to find the next session, identify its timezone, set a reminder, find a weekend session and explain what Plus adds. Observe confusion before asking whether they like the design. These interviews are exploratory, not demand proof.

