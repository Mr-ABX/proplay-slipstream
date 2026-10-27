# Home tables and standings rail edges
21 October 2026

Latest multi-screen finishing pass, shared navigation and current previews: [25-screen-consistency-polish](../25-screen-consistency-polish/README.md).

[Home](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=12-107) · [Drivers](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=17-165) · [Constructors](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-452)

Removed the repeated rounded row outlines that caused pinched joins in Home's Top Drivers and Top Teams. Each table now has one 12 px rounded exterior, square internal joins, thin horizontal separators, and restrained alternating solid shades (#11161D / #171E27). Only the first row's upper corners and last row's lower corners are rounded. Rank separators are quieter. Table dimensions remain 350 × 120.

Driver and constructor card rails now use 2.4 px editable gradient strokes, fading to transparent at both ends. This softens the visible end caps without raster artwork. Updated both main components and all eight current coloured instances; team colours and diagonal textures are retained. Outer card borders were softened.

Visual close-ups passed for both tables and representative cards. Home and both standings pages have unchanged dimensions and no visible text outside its direct parent. Existing content, image slots, component properties and Records redesign were retained. No images generated.

Current previews are in previews/. figma-state.json records the targets; layout-audit.json records bounds and styles. Inspect existing nodes before changing them again.

