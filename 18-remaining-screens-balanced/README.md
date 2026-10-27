# Slipstream — four remaining screen drafts
20 October 2026

The current dark theme is retained. Balance comes from softer daylight imagery, not white cards, neon, laser streaks or heavy glow.

## Figma screens

- [Constructor standings](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-452)
- [Upcoming races](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-453)
- [Completed races](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-454)
- [More menu](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-455)

All four are built from native editable text, frames, vectors and component instances. Constructor cards, race rows and settings rows are reusable components with editable text properties. Existing shared navigation and icon components are reused. Source screenshots and previous drafts were preserved.

## Imagery

Exactly two images were generated and copied into assets/: the warm daylight circuit scene used in Upcoming Races, and the white/red studio car used in More. They are original illustrative concept art, not documentary event photography or official team assets. No full-screen UI rendering is used as the deliverable.

Team initials are editable monogram placeholders, clearly named as asset slots in Figma. Approved team logos can replace them later. Country codes replace flag art for this draft. This is a restrained interpretation of the supplied layouts, not a pixel-perfect reproduction.

## Checks and limits

All four screens were visually reviewed. Recursive layer checks found no visible text outside its immediate parent and no literal backslash-n strings. The only raster image fills are the two generated artwork placements. Width is 390 px throughout. Previews are saved under previews/, and exact node IDs plus checks are in figma-state.json and layout-audit.json.

Names, points, race dates, countdowns and totals are sample design content derived from the supplied artwork. They are not a verified 2026 calendar or live standings. The source's Bahrain/Malaysia mismatch was replaced with a consistent Bahrain event/circuit pair, without validating its sample date. The Mexico cross-month label uses OCT–NOV.

These are design drafts, not a working Flutter build or a wired prototype. The long More layout represents scrolling content; scrolling behaviour and fixed bottom navigation still need implementation/prototype work.

The interrupted construction was resumed from saved node IDs after a read of the canvas. Do not replay screen-spec.json as a creation plan over these existing screens.


## Latest constructor-card refinement
The constructor cards were refined in place after this export. They now contain editable diagonal vector textures, curved coloured left rails and blank logo slots. The latest previews and notes are in `../19-constructor-card-refinement/`. Other screens are unchanged.
