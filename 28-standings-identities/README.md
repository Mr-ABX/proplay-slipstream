# Standings tabs, helmets and team emblems
21 October 2026

[Drivers in Figma](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=17-165) · [Constructors](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=25-452) · [Home Top Teams](https://www.figma.com/design/HXxVfC9936WPH0XlIzlnr4?node-id=12-250)

Completed:
- Both selected Standings tabs use the exact red gradient, inside edge, inner shading and restrained outer shadow of the refined Races tab.
- Drivers / Constructors labels now hug their text and are centred horizontally and vertically in all four buttons.
- Added identified helmet cutouts for Antonelli, Russell, Hamilton and Verstappen to the existing driver cards. No helmet graphics were invented or generated.
- Added Mercedes, Ferrari, McLaren and Red Bull emblems to Constructors. Logos are editable SVG vectors with swappable component properties.
- Added Mercedes, Ferrari and McLaren logos to Home Top Teams, with separate small components. Updated the team-row component's default Emblem.
- Removed the constructor slot's former dashed placeholder border and raised logo opacity to 100%.

[Previews](previews/) · [Asset sources and release status](asset-credits.md)

## Production asset limitation

The four helmets are 2025 assets extracted from an official FIA-hosted Monaco media kit, not verified 2026 equipment. The embedded originals are only around 100 × 94 px; they are layout references and need higher-resolution replacements for crisp production artwork. No open commercial licence was established for this set, Ferrari's SVG or Red Bull's SVG. They are labelled permission-pending in the asset register and off-canvas Figma handoff note. Do not treat this draft as rights-cleared for app-store publication.

Mercedes and McLaren source pages label their simple geometry public-domain, but trademark rights remain. Full sources, presentation colour changes and the unresolved rights are listed in the register. No app or store release occurred.

## Validation

Visually checked both complete Standings screens and Home Top Teams. All four tab labels are centred (within 0.000004 px). No visible text overflow was found across Drivers, Constructors or Home. The shared navigation, card textures, points, ranks and existing Home layout were retained; inherited sporting data remains illustrative.

