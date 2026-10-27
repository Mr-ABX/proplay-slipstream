# Slipstream — profile review batch 1

Completed 23 October 2026 with Figwright in the team file's **Final Designs/Systems** page. Find **09 / PROFILES — Batch 1 review • illustrative data**, at x=15700, y=-7400. The plugin does not expose a verified file key, so no guessed Figma URL is provided.

## Delivered

- Driver Overview — `42:3081`.
- Driver Results — `42:3082`.
- Constructor Overview — `42:3083`.
- Constructor Results — `42:3084`.
- A local foundation collection: **19 variables**, including brand/neutral/team colours, spacing and radii.
- **9 local text styles**, using Manrope and Inter. New screen text/cards use local styles and colour bindings; original imported bindings remain untouched.
- Reusable metric component with **Value / Label** properties, plus a native driver-result-row master. The review cards remain editable native frames; not every repeated row has been replaced by a component instance.

The four detail screens use the existing dark palette, restrained Mercedes accent, red selected-tab shading and header-only racing artwork. Driver and constructor pages share a shell while presenting different information. Tables separate qualifying, finish and points; constructor tables show each driver's result and their combined GP points. Birth date is inside the driver's facts card. Missing average-finish data is shown as unavailable.

## Review and interaction

Figma accepted links between Overview and Results in each profile pair, BACK actions, and the Antonelli card in the team line-up to his overview. No existing Home or Standings interactions were altered. Favourite, Share, Season and Sprint are visual controls in this batch; their full flows have not been built. Prototype links were checked structurally, not through a live-device runtime test.

This is the requested review checkpoint. Career, qualifying, compare, further team tabs, race/calendar, news/ads, utilities, policies and social templates remain in the next stages. No new image generation was used.

## Data and imagery

**This is a design review, not a live data feed.** The chart, recent form, results rows and constructor performance metrics are illustrative. The two source-draft point totals are used for layout continuity; 340 + 238 = 578 in the team contribution example.

Driver identity, nationality, number, birthday and headline statistics were checked against the [official Kimi Antonelli profile](https://www.formula1.com/en/drivers/kimi-antonelli), accessed 23 October 2026: 340 season points, 17 GP races, 8 GP wins, 14 GP podiums, 6 GP poles; birthday 25 August 2006. The result rows and chart are not derived from those statistics. A real provider and metric definitions must replace the illustrative data before release.

The Antonelli photograph reuses the existing Kuyper CC BY-SA 4.0 reference; Russell's line-up portrait retains its existing Jen Ross CC BY 2.0 source. Team emblems and header artwork also come from the existing asset library. Existing source credits and production-permission notes remain applicable; no new licence clearance is claimed.

## Verification and files

All **4,989 pre-existing page nodes** remain present with unchanged positions, dimensions, text, fonts, fills, strokes and visibility in the checked fields. No visible text overflows its immediate container in the new review screens/notes. Chart endpoint clipping was corrected. The metric component exposes its Value and Label properties.

`previews/` holds the four 2× screen exports and the annotated overview. `exports/` contains native vector PDFs. `figma-state.json` records IDs, local foundations, limitations and audit results. `Slipstream-Profile-Review-Batch-1.pdf` includes a visible data-status cover before the four screen exports.
