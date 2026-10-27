# Race cards and header polish
21 October 2026

Later update: [compact Races hero, cards and active tab polish](../27-races-compact-polish/README.md).

[Open Upcoming Races in Figma](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-453) · [Completed Races](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-454)

- Both Races tabs now use venue photographs under dark gradients, rounded card clips, soft red left-edge accents, circular flags and a clearly separated date column.
- Upcoming / Previous controls match the existing Standings toggle geometry, colours, corners and typography.
- The supplied “Cinematic Red Racing Arcs on Charcoal 1” artwork is confined to the headers of News, Drivers, Constructors, both Races screens and More. Home was not edited in this pass.
- Cards retain editable text, flags, overlays and component properties. Six venue-photo components can be swapped through the race-row component's Venue image property. Upcoming rows use a calendar; completed rows use a finish flag.

Final screenshots are in [previews](previews/). [Image credits](asset-credits.md) include sources, authors, licences and crop notices; the same register is included off canvas in Figma. No new images were generated.

Verification: inspected both complete Races screens, header changes and card close-ups. The seven-screen geometry check found no visible text outside its immediate parent. Toggle fills and corner values match Standings; each is 350 × 44 px, with 169 × 36 px buttons. Headers are clipped and end before main content.

This is a visual design draft. Dates, points, race counts and countdowns inherited from reference artwork remain illustrative, not verified live race information. Photographs are archival venue illustrations, including Qatar's 2013 MotoGP venue photograph and Baku's historic Maiden Tower. This pass does not implement data feeds, scrolling or app navigation.

