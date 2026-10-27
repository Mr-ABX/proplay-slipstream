# Slipstream Home — editable reference rebuild
20 October 2026

**Historical structure-pass record.** Home was refined in place on 21 October 2026. See [the current refinement notes](../21-home-refinement/README.md) and [current node state](../21-home-refinement/figma-state.json). The asset and sizing notes below describe the earlier pass.

[Open Home in Figma](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=12-107)

## Scope
Home only. Reference: “Slipstream Formula 1 Home Dashboard 1”, node 9:6 in the user's updated file. The source references and original vector logo were preserved.
Built at 390 px width; this is the editable structure pass, awaiting original assets. It is not a completed pixel-exact trace or a functioning app.

## Editable sections
Brand header and existing vector logo; Home title and tagline; next-race card, session and countdown; news card and pagination; top drivers; top teams; wallpapers; records; five-item navigation.

Reusable main components sit separately to the right of the Home screen: icon assets, icon buttons, section headings, driver/team rows, records cards and navigation items. Screen uses 46 component instances and 75 editable text nodes. Variables and text styles are local to this file.
Reference text, points, dates and headlines are copied as artwork content, not verified current sporting facts. Countdown is static.

## Remaining assets
Nine image slots: COTA artwork, news photo, three driver portraits, three team emblems and wallpaper preview. User is sourcing these. Slots are named ASSET SLOT in the layer tree. No full-screen screenshot is used inside the rebuilt screen.
Exact source typeface is unknown. Inter with matched weights is provisional; replace after font confirmation. Do not claim exact typography.
Original photos, textures and decorative background streaks have not been recreated. Image-dependent visual matching follows asset placement.

## Checks
Visual review completed; all sections visible. Final readback found no text overflowing its direct parent. All font segments are Inter. No image-filled nodes in the rebuild. This confirms editable structure, not complete accessibility or production functionality.
Buttons and navigation are not wired to other screens. Source-code integration, billing and live data are outside this task.

## Continuation
Use figma-state.json to resume. Do not rerun construction scripts blindly; inspect existing returned IDs first. Update this Home in place after assets arrive, then review before starting another screen.

