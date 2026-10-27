# Slipstream — race details and calendar / batch 2

**Map update, 23 October:** the current Figma upcoming US race now includes a native COTA geographic map preview above Open in maps. Its updated PNG/vector PDF and source/attribution notes are in [batch 5](../38-policy-edge-states-and-handoff-batch-5/README.md). This folder's original batch-2 review exports are retained as the earlier snapshot.

Completed 23 October 2026, using Figwright on **Final Designs/Systems** in the user-reported **Slipstream Initials - (Refreshed 01 | Team File)**. The plugin does not expose a verified file key/title.

## Find the designs

**10 / RACE DETAILS & CALENDAR — Batch 2 review**, at x=15700, y=-5500:

- Upcoming United States race detail: `44:3557`.
- Completed Singapore race detail: `44:3558`.
- October calendar, 23 Oct selected: `44:3559`.
- Reminder setup overlay, visibly marked prototype: `44:3560`.
- Native session-row master: `44:4453`, with Session / Date and timezone / Start time / Duration properties.
- Native circuit-information master: `44:4465`, with Circuit / Location / Length / Race laps / Distance properties.

**10B / CALENDAR — Selected-day states**, at x=15700, y=-3700:

- 24 Oct: `44:4000`.
- 25 Oct: `44:4140`.
- 11 Oct: `44:4280`.

All text, cards, icons and flags are editable Figma layers. Photos remain image fills. Existing local Manrope/Inter styles, neutral variables and #FB010B are reused. Header artwork is confined to the header. Repeated screen rows are native editable frames; the separate masters support later reuse rather than implying every row is an instance.

## What changed

Upcoming leads with the next session, a reminder action and a concise weekend agenda. Completed leads with the winner and a five-driver classification, then weekend recap and the same circuit block. Calendar selections use the same session data as the detail view. Maps are external actions; no location permission is needed for these links.

The primary calendar prototype supports **11, 23, 24 and 25 October**. Session cards open the matching race detail; the recent/next-race cards connect the two races. Upcoming detail links back to Calendar. Back, map, official timetable and full classification actions are configured. The reminder button opens a review overlay and Done closes it; it does not schedule a notification.

Share, previous/next month and other calendar dates remain visual controls. October weekend dots include Bahrain, Singapore, the US and Mexico; only the stated four selected dates have agenda states. No existing Home/Races links were changed. The new screens can be connected to them after review.

## Shared data and facts

[race-data-model.json](race-data-model.json) is the single handoff example: raceId, sessionId, UTC starts, source references, race/session states, circuit facts and published result rows. Calendar agenda values were derived from that model. The upcoming table was cross-checked against the same derived times.

The example viewer timezone is **Europe/London**. US practice/qualifying display BST; the 25 Oct race displays **20:00 GMT**, after the UK clock change. Do not apply one fixed UTC offset to the entire weekend. Source times are checked against the [official US local-time timetable](https://www.formula1.com/en/latest/article/formula-1-msc-cruises-united-states-grand-prix-2026.2u6li2pzNhPzL3TSYaagrm). Austin's scheduled race is 56 laps. [Circuit facts](https://www.formula1.com/en/racing/2026/united-states).

The completed view uses the [published Singapore classification](https://www.formula1.com/en/results/2026/races/1296/singapore/race-result): Verstappen, Leclerc, Antonelli, Norris and Piastri are the displayed top five. Full results open externally. The prototype does not claim a separately verified FIA final/provisional status. [Singapore circuit facts](https://www.formula1.com/en/racing/2026/singapore).

The [Singapore full local-time timetable](https://www.formula1.com/en/latest/article/formula-1-singapore-airlines-singapore-grand-prix-2026.1OXwlTH5jrpTiZX2Dvg7qE) takes precedence over its landing-page schedule where qualifying start times differ. Calendar weekend dates/rounds come from the [official 2026 calendar](https://www.formula1.com/en/racing/2026). Sources accessed 23 Oct 2026. This is a static design snapshot before US FP1, not a live feed or commercial data licence.

## Imagery and release boundaries

No new images were generated. Austin reuses the existing AI circuit concept and must not be presented as an exact venue photograph. Singapore reuses BugWarp's archival 19 Aug 2023 venue-preparation photograph: [source and CC0 designation](https://commons.wikimedia.org/wiki/File:Preparations_for_the_2023_Singapore_Grand_Prix_-_BugWarp_20.jpg). It is background context, not a photo of the 2026 race. Existing header/flag sources remain in the project asset register.

Before production: connect an authorised data provider, implement date-aware timezone conversion and refresh/error handling, supply actual notification permission/scheduling, connect the platform share sheet, and confirm asset/data permissions. No live timing, telemetry or radio coverage is promised by these static designs.

## Review files and checks

- `previews/`: 2× PNG screen/state exports and a 1× overview.
- `exports/`: native Figma vector PDFs.
- `Slipstream-Race-Calendar-Review-Batch-2.pdf`: review cover, three main views, three selected-day states and reminder overlay.
- `figma-state.json`: node IDs, foundations, components, data and preservation checks.
- `handoff-derived.json`: date-aware values and verification output from `build-handoff.py`.

Preservation and bounds results are recorded in the state JSON. Prototype actions were accepted and inspected structurally; no live device/backend test is claimed. Step 3 remains **news reader/source post, native ads and feed placement**.

