# Slipstream — Developer design system v1.0 / final handoff

[Open in Figma](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=52-2893) · [Three-page developer reference](Slipstream-Developer-Design-System-v1.pdf)

Built from the existing app screens on 22 October 2026, using Figwright. Manrope is primary, Inter is secondary, and brand red is **#FB010B**.

## What developers need

1. **Foundations:** semantic colours, shared type styles, spacing, radii and the 390 / 350 px reference layout.
2. **Core components:** live instances of the actual card, row, record and navigation masters. Their measurements are labelled.
3. **Build & copy:** selected-tab styling, essential behaviour guidance, layout rules and destination-file checks.

The segmented tabs are now a reusable component set with `Selection = First / Second` and two editable label properties. The five existing navigation variants remain available. Existing component masters are reused; historical components are preserved.

## Organised Figma file

| Section | Contents |
|---|---|
| 00 / START HERE | Three developer boards |
| 01 / COMPONENTS | Labelled component masters, navigation variants, tabs and icons |
| 02 / SCREENS | The seven current app frames, aligned in one row |
| 03 / BRAND | The eight-page brand guide; **your review is still pending** |
| 04 / ASSETS | Swappable photos, flags, helmets, logos and existing source-credit notes |
| 90 / REFERENCES | Original screen references, original raster brand guide and the preserved unclassified swatch |
| 91 / ARTWORK | Original supplied artwork |
| 99 / PRESERVED | Earlier Home draft, original logo and older record component |

All **4,520 original layers** remain present. Their content, visual properties and dimensions are unchanged. Screens retain their internal positions. The original logo group's descendant coordinates translate with its move; its geometry is unchanged. Page, collection and style names were cleaned up while retaining IDs and bindings. See `preservation-audit.json`.

## Copying to the client

Keep this file as your private master. Test copying an approved bundle containing the screens, their component masters and referenced asset components. In the destination, confirm that component masters resolve locally and check fonts, styles, variable bindings, images and source credits. Reconnect anything still pointing to the private file. Copy only reviewed/approved material.

`component-index.json` lists the available masters and their component dependencies. `design-tokens.json` records the measured values; it is a developer reference, not an automatic Figma import file.

Loading, empty and error states are **implementation guidance**, not completed screen flows. Production Flutter work still needs text scaling, safe areas, contrast and touch-target checks. Existing draft data and third-party asset-rights notes remain unchanged.

Final organisation audit, 22 October: all original nodes present, all inspected instance-to-master links resolve, shared fonts/colours match the approved foundation, and no visible text overflows its immediate frame in the seven app screens, developer boards or editable guide. The archive section was tightened without moving its original contents. The tab labels now use the shared Control text style. See `final-audit.json` for scope and remaining work.
