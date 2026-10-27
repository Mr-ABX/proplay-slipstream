# Slipstream — Brand guidelines v1.0

Completed 22 October 2026 using the installed Figwright connection.

[Open the eight-page PDF](Slipstream-Brand-Guidelines-v1.0.pdf) · [Editable Figma section](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=45-2585) · [Page overview](previews/guide-overview.jpg)

## Approved foundations

- **Primary typeface: Manrope.** Headings, card titles, tabs, buttons and navigation. Bold and ExtraBold for hierarchy; Medium for compact controls.
- **Secondary typeface: Inter.** Body text, metadata, statistics and race timing. The existing italic logo wordmark remains part of the logo lockup.
- **Primary red: #FB010B.** User-approved on 22 October. This overrides the previous working #FA0737 and the older source guide's inconsistent reds.
- Charcoal app surfaces are retained. Light editorial guide pages balance the dark cover and product examples. Team identities and flags retain their own colours.

## Eight editable pages

1. Cover and brand proposition.
2. Logo system: primary, reverse and monochrome symbols.
3. Brand foundations: six core colours and type pairing.
4. Logo use: clear space, digital minimum-size example and misuse rules.
5. Typography: Manrope / Inter roles, weights and current product scale.
6. Visual language: balanced imagery, local overlays and selected-tab shading.
7. Digital applications: illustrative app, social and landing-page compositions.
8. Handoff: design, development, assets and voice checklist.

Text, geometry, logo paths and examples remain editable in Figma. The imagery example reuses the existing user-supplied circuit photograph from the Home widget; only that photograph is raster artwork. No new images were generated or sourced from the internet for this pass.

The clear-space and 40 px symbol rules are design guidance introduced in this edition. Check the mark at its real rendered size; increase it if its car detail becomes unclear. The product scale records the current draft, including compact labels; production still needs text-scaling, contrast and tap-target validation.

## Main app update

Updated Home, News, Drivers, Constructors, Upcoming Races, Previous Races and More, plus relevant shared text styles, navigation variants and card masters. The two existing brand-accent variables now both resolve to #FB010B. Logo colour, tab borders and their red shading were harmonised. Team-specific Ferrari red was separated from the brand binding where needed. Race-date text boxes were narrowed to fit their clipped columns.

This is a Figma design update. It does not update a Flutter build or verify the race dates, news, standings or countdown shown in the draft. Existing imagery and team-identity production-rights notes in [28-standings-identities](../28-standings-identities/README.md) continue to apply.

## Files

- `exports/`: eight individual vector PDF exports from Figwright.
- `Slipstream-Brand-Guidelines-v1.0.pdf`: combined A4 landscape guide.
- `previews/`: eight page previews and overview.
- `app-previews/`: the seven updated screen previews at 2×.
- `assets/`: red, light and dark symbol SVG exports from the native masters.
- `design-tokens.json`: approved foundation values and role mapping.
- `figma-state.json`, `layout-audit.json`: saved IDs, verification scope and limitations.
- `build-export.py`: combines exported pages and rebuilds the overview.

The original input PDF, raster reference guide and historical three-page review PDF are preserved in their existing locations.
