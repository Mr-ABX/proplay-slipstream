# Compact Races polish
21 October 2026

Later update: [Standings tabs, helmets and team emblems](../28-standings-identities/README.md).

[Open Upcoming Races](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-453) · [Completed Races](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-454)

- Next Race widget: 256 → 180 px high (29.7% reduction), with tighter title/circuit/footer grouping and a revised image fade.
- Shared schedule/archive row: 104 → 92 px high (11.5% reduction). Large numbered boxes replaced with small muted R19/R20/R21 labels below circular flags. Race names, circuit names, status and dates retain separate aligned areas.
- Photos: lowered opacity, stronger directional readability gradient and a bottom fade. Existing six reusable venue-photo components are retained; no new photos or generated assets.
- Races active tabs: subtle red vertical gradient, thin bright edge and restrained inner/outer shadow inspired by the supplied reference. Standings tabs and other pages were not edited.
- Upcoming screen height reduced from 898.2 to 786.2 px; Completed screen reduced from 630.2 to 594.2 px. Shared navigation follows the content.

Native component structure, editable texts, flag swaps and venue swaps are preserved. Round digits remain bound to the original component property; the “R” prefix is a separate text node.

Both complete screens were visually reviewed. Geometry checks found no visible text outside its immediate parent. Current screenshots are in [previews](previews/).

Existing image attribution remains in [the preceding asset register](../26-race-cards-and-headers/asset-credits.md). Dates, race counts, countdowns and standings remain illustrative design copy, not verified live sports data.

