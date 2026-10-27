# News and driver standings — editable drafts
20 October 2026

- [News screen](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=17-164)
- [Driver standings](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=17-165)

Both screen structures are saved in the existing Slipstream Figma file through Figwright. Home and original references were preserved.

## What is ready
News has editable categories, lead story, pagination, story carousel, editor collection, video row and navigation. Driver standings has an editable Drivers/Constructors switch and four reusable driver cards. The shared components provide editable text properties, image slots and native vectors. The constructor screen itself is not built in this pass.

This polish pass centred category labels, corrected wrapping driver numbers, added team-coloured position badges, replaced temporary status glyphs with a reusable vector component, refined header buttons and navigation, and added phone home indicators. Existing design variables and component instances were reused.

## Verification
Both screens were visually inspected after the fixes. Recursive layer inspection found no visible text outside its immediate parent and no literal backslash-n sequences. Both screens are 390 px wide. News contains 41 text nodes, 30 instances and 35 vectors; standings contains 31 text nodes, 25 instances and 23 vectors, including hidden historical status text. The output screens contain no raster image fills: the UI is represented by editable layers.

Saved previews: `previews/17-164.png` and `previews/17-165.png`. The exact audit and node ledger are in `layout-audit.json` and `figma-state.json`.

## Still pending
The dedicated photo and helmet slots await your approved assets. Background texture, exact font matching, minor secondary action treatments and final visual fidelity remain for the next refinement pass. Current typography uses the file’s existing Inter foundation as a provisional match. These are editable drafts, not pixel-perfect final reproductions.

Names, headlines, season and points follow the supplied artwork; they are sample design content, not verified live sporting data. Neither screen is a functioning app or wired interactive prototype. The Drivers/Constructors switch is currently visual only.

Original reference exports are preserved in `references/`.

## Latest driver-card refinement
The driver cards and tab styling were refined in place to match the constructor treatment: native diagonal textures, curved team-colour rails, circular chevrons and empty helmet slots. Current previews and checks are in `../20-driver-card-refinement/`.
