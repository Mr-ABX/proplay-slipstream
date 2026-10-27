# Slipstream — policies, recovery states and handoff / batch 5

Built 23 October 2026 with Figwright in **Slipstream Initials - (Refreshed 01 | Team File)**, page **Final Designs/Systems**. The routed title is verified; no file key is exposed. Existing designs remain in place.

Open **review-gallery.html** for the visual review. The quick overall checklist is **PLAN-STATUS.md**.

## What changed

- **Batch 10 map fix:** a compact, editable Circuit of the Americas map is now above **Open in maps** in the upcoming race's Circuit information card. The card/screen grow to fit; source information remains below. The preview and button open the same external circuit search. No live location permission or turn-by-turn navigation is implied.
- **15 / Policies & About:** Privacy, Terms, Credits & rights, Images & identities, About and Data & sources. Manrope headings, readable Inter text and the quieter native gradient header are reused.
- **16 / Recovery states:** offline News, failed feed load, unavailable race data, missing story, failed wallpaper preview, denied notifications and failed feedback with its retained sample draft.
- **15B:** four review-only provider/source sheets. These explain external handoffs without imitating operating-system or consent-provider UI.
- **17 / Handoff:** shared state-card master with Title / Message / Show icon properties; a clickable state index; map-preview fallback; native-ad no-fill behaviour; engineering and release checks.

The latest map preview is a native vector rendering from a small OpenStreetMap geographic extract, not an AI-generated map or a photograph. Roads, track context and the approximate circuit-centre pin are editable; this is not an official entrance or routing map. Attribution is visible and linked. [OpenStreetMap source/licence](https://www.openstreetmap.org/copyright), [API extract](https://api.openstreetmap.org/api/0.6/map?bbox=-97.661,30.122,-97.620,30.145). Accessed 23 October 2026. The ODbL source, native SVG and bounds are retained in `assets/`.

## What is connected

**119 control reactions** were read back successfully. Main bottom-navigation masters now link the five tabs. Home routes to the US race, calendar, notifications, Antonelli, Mercedes, wallpapers and records. More/Settings link the utility and policy destinations. News **View all** opens the new sample feed. The new recovery examples have a retry, safe alternative or return route.

These are selected example journeys. Only the prepared Antonelli/Mercedes profiles and US/Singapore race details are linked; unrelated roster items are not routed to the wrong profile. Older copied news headlines are not routed to a differently titled guide. Share/store rating need the real platform implementation and verified listing. First-load and refresh behaviour need implementation checks: the local refresh icon exists, but a complete loading frame was not located in this inspection.

## Review drafts and implementation boundaries

Policies are **not approved for publication**. The controller/publisher, monitored contacts, actual SDK/data flows, legal grounds, retention, transfers, audience assessment and rights grants still need confirmation. See `policies/release-facts-checklist.md`. [ICO privacy information](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/what-privacy-information-should-we-provide/) and [Google Play User Data](https://support.google.com/googleplay/android-developer/answer/10144311?hl=en) support the disclosure inventory; this design pass is not an audit of a live build.

Advertising privacy options must launch the configured provider flow when applicable, not a cosmetic toggle. [Flutter UMP guidance](https://developers.google.com/admob/flutter/privacy). No consent, device setting, download or feedback submission is changed by this Figma review. Retry links open prepared visual states. Favourite choices remain independent examples because of the current Figma plan's prototype restrictions.

Image/mark/data permissions remain separate from an independence notice. [Formula 1 IP guidance](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt). Wallpaper downloads stay disabled pending approval. Photo creators, source links and licence notes are carried through from the existing project registers; publication still needs the publisher's rights review.

## Checks and files

All **9,195 pre-existing nodes** remain. The only existing visual/geometry changes are five intentional batch-10 map-related nodes: section height, race-screen height, circuit-card height, map-button position and source-card position. Pre-existing child order is preserved. Existing controls gained only the documented prototype links. No new text overflow or invalid route destination was found. PNG exports were visually inspected; no live-device/backend test is claimed.

- `figma-state.json`: verified file/page, IDs, component API, routes, preservation audit and limitations.
- `route-readback.json` / `existing-reactions-before.json`: structural interaction checks and original interaction snapshots.
- `previews/`: actual Figma PNG exports. `exports/`: native one-page vector PDFs.
- `policies/`: reviewable policy copy, missing-facts checklist and primary sources.
- `PLAN-STATUS.md`: completed, next and deferred work.
- `social-starter-content-queue.md`: parallel planning only; nothing scheduled or published.

Next sequence step: **Step 6 — social templates**. Additional profile tabs remain deferred until their data and value are confirmed.
