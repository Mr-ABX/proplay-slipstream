# Slipstream — light major screens + first run

Built for review on **26 October 2026** using the connected **Figwright** plugin.

[Open the visual gallery](review-gallery.html) · [Light screens PDF](exports/Slipstream-Light-Major-Screens.pdf) · [Dark + light onboarding PDF](exports/Slipstream-Onboarding-Dark-and-Light.pdf)

## Where to look in Figma

File: **Slipstream Initials - (Refreshed 01 | Team File)** → **Final Designs/Systems**.

| Section | Contents |
|---|---|
| **22 / MAJOR SCREENS — Light mode · copied from 04** | 7 light copies: Home, News, Drivers, Constructors, Upcoming Races, Completed Races and More |
| **23 / ONBOARDING — Dark · Splash + first run** | Splash → Welcome → driver → team → reminder information → complete |
| **24 / ONBOARDING — Light · Splash + first run** | The same 6 screens in light mode |
| **25 / THEMES & FIRST RUN — Components and handoff** | Reusable button masters with editable labels and a short developer handoff |
| **26 / FIRST RUN — Driver & team selection states** | 16 supporting states: 4 driver and 4 team examples in each theme |

The requested reference screenshots were not attached in this turn. These are initial branded designs based on the existing file and your described flow.

## What changed

The entire original major-screen section was cloned **before** any theme edits. Geometry, information hierarchy, portraits, helmets and team identities remain familiar. Light surfaces, darker text, quieter texture/fade layers and a translucent pale navigation bar replace the dark treatments. Photo-backed feature cards keep dark overlays for legibility. The light More screen correctly shows dark mode as off.

Brand primary stays **#FB010B**, with **Manrope** primary and **Inter** secondary. A separate light semantic collection contains 16 colours. Small red text uses **#C9000A**; new white-label CTAs use **#D40009**. This preserves the brand while improving text contrast. Figma uses a separate collection and local instance overrides; it is not a complete automatic theme-switching system.

New splash graphics and welcome/completion illustrations are native editable vector shapes. Approved logo, existing portrait photos and team-emblem components are reused. **No new AI images were generated.** Photography remains raster; it has not been represented as fully editable vector art. Existing asset credits/rights limits still apply: see the [portrait register](../25-screen-consistency-polish/asset-credits.md), [additional portrait credits](../21-home-refinement/asset-credits.md) and [team-emblem register](../28-standings-identities/asset-credits.md).

## Flow decisions

- **Explore first** bypasses setup. Driver and team choices can be skipped and changed later.
- Nothing is preselected. Four examples per picker demonstrate selection; the app should populate its full eligible roster from the data source.
- The notification page explains reminders. Both Continue and Not now proceed without claiming permission. Request real OS permission when someone sets their first reminder.
- The completion screen makes no claim that favourites were saved or notifications enabled.
- Splash is tappable for Figma review. Do not add an artificial launch delay or duplicate spinner in the app.
- Major light-to-light navigation and both first-run flows are linked. Existing links into detail screens still open their dark versions because **inner-screen light mode was outside this request**.

## Verification and build limits

**Preservation:** 11,574 baseline nodes on this working page remained present and unchanged. No original layer was removed or edited. New sections were checked against existing section bounds with no overlap.

**Prototype:** 173 expected links were read back with no destination mismatches. This is a structural link check, not a full device interaction test. Linked picker states demonstrate visuals; they do not persist real preferences or permissions.

Before shipping, developers must implement stored nullable driver/team IDs, onboarding-completion state, retained choices on Back, system/user theme selection and real OS permission outcomes. Check safe areas, short devices, text scaling, native launch-icon cropping, denied permissions and returning-user bypass. New buttons and row hit areas are generous; this is not a complete accessibility audit of every legacy screen.

Dates, points, counts and stories inherited from the source major designs are **unverified sample content**, not refreshed live sports data.

The [research notes](research/onboarding-guidance.md) link current Apple, Android and W3C guidance and distinguish platform requirements from our design recommendations. No account, location, tracking or calendar-write permission was added.

## Files

- `design-manifest.json`: frame IDs, palette, source registers, exports and preservation/link results.
- `source-to-light-node-map.json`: all 2,294 source-section node mappings.
- `prototype-links.json`: expected destinations for handoff.
- `previews/`: 35 native Figma PNG exports, including supporting states.
- `exports/`: combined PDFs; individual vector exports are in `exports/pages/`.
- `assets/2-495.svg`: current approved vector mark exported from this file.

