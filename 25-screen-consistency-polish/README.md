# Screen consistency and finishing pass
21 October 2026

Later update: [race cards and non-Home header polish](../26-race-cards-and-headers/README.md).

[Open Slipstream in Figma](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=12-107).

Completed the requested design updates across Home, News, driver standings, constructors, upcoming races, completed races and More.

- **Home:** removed the race card's inner shadow and red wash; confined the photo/fade to the header portion; corrected the pin/calendar icon frames and row alignment; refined actions. Ranking rows increased from 40 to 48 px while retaining one outer border and alternating shades.
- **Navigation:** one component set with five Active variants. All seven screens use instances at 390 × 64 with the correct active page, 16 px top corners and square bottom corners. Previous bars are hidden for recovery. Simulated phone status bars and home indicators are hidden and removed from layout flow.
- **News:** lead, three story thumbnails, collection and video use real web-sourced photographs with native crop frames and readable overlays. Photos are free-licensed rather than public-domain; attribution and ShareAlike conditions remain applicable. No images generated. Sources are listed in asset-credits.md and in an off-canvas Figma handoff panel. The video placeholder was relabelled to match its Mercedes image.
- **Races:** a distinct full-image hero with grouped title/circuit and country/date footer; polished schedule/archive cards with circular editable flag instances. The source's mismatched Bahrain/Sepang text was corrected to Bahrain Grand Prix / Bahrain International Circuit. Dates and countdowns remain unverified sample design content.
- **More:** wallpaper card reduced from 182 to 88 px, with compact copy and a separate image area.

The Home header-only background and existing Records design were retained. Seven screen audits found no visible text outside its direct parent and no visible status bars. Every navigation instance is full width with the expected state. Visual checks covered all screens or their changed sections. Previews are in previews/; continuation IDs and checks are in the JSON files.

This remains an editable design draft. Live news feeds, event data, scrolling behaviour and prototype links have not been implemented. Inspect existing nodes before further changes; do not rerun previous build scripts over these screens.

