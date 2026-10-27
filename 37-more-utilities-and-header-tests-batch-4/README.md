# Slipstream — More utilities and header tests / batch 4

Built **23 October 2026** with Figwright in **Slipstream Initials - (Refreshed 01 | Team File)**, page **Final Designs/Systems**. No file key is returned; no guessed URL is supplied.

Open **review-gallery.html** for the quickest review. It links the header comparison and three grouped PDFs.

## What is built

**20 primary review views**, with supporting prototype states:

- Wallpapers: tag-filtered gallery, four bounded previews and asset-specific usage sheets. Download stays disabled pending publisher approval.
- Records: driver and constructor championship-title views, with tied ranks and explicit completed-season scope.
- Personalisation: Your paddock hub, saved list/remove/undo/empty states, driver/team choice previews and Appearance.
- Settings/support: settings hub, notifications/reminder previews, FAQ answers, empty/filled feedback forms and confirmation.

Find sections **12 / WALLPAPERS & RECORDS**, **13 / PERSONALISATION** and **14 / SETTINGS & SUPPORT**. **12B** holds the header comparison and reusable masters; **13B/14B** hold supporting linked states. All are placed away from the existing design.

## Header direction

**A** uses your supplied racing-waves image, clipped to the header with an editable fade into charcoal. It is applied to wallpapers and records. **B** is a native gradient with restrained red tint and subtle vector grain, applied to personalisation/settings/support.

Recommendation: retain the special Home artwork; retain racing arcs on main tabs; use A for visually led discovery subpages and B for quieter utilities. The brand primary remains **#FB010B**, with Manrope and Inter. Previous screens were not retrofitted in this pass.

The image master is `53:3473`; the editable gradient master is `53:3474`. The image remains a bitmap, while the gradient/texture and UI remain editable layers. No new images were generated.

## Prototype limits

The current Figma plan rejected multi-action reactions and Set Variable actions. Basic navigation and overlays are used instead. Filter, FAQ, usage, saved-story and reminder examples have linked states. Favourite paths demonstrate **independent changes from Antonelli + Mercedes**; combined preference persistence is not simulated.

Driver search and text entry are visual inputs; tapping the feedback message demonstrates a prefilled example. Alternative feedback-category choices remain visual. Feedback is not sent, device permissions are not changed, notifications are not scheduled and wallpaper files are not downloaded.

The pickers include four driver and three team examples, not a verified complete roster. The dark Appearance view does not imply a shipped light theme. Legal/About destinations and broader edge-state/handoff integration remain for **Step 5**. Existing entry-point links were preserved.

## Data and permissions

Records show **title totals through 2025**, not current race wins or an overall greatness ranking. Hamilton/Schumacher share seven; Fangio has five; Prost/Vettel/Verstappen have four. Ferrari/McLaren/Williams/Mercedes lead the displayed constructor selection with 16/10/9/8. Sources: [official driver guide](https://www.formula1.com/en/latest/article/the-beginners-guide-to-the-f1-drivers-championship.53MjXJzTDxQnfxfoCLnxNZ), [Fangio](https://www.formula1.com/en/information/drivers-hall-of-fame-juan-manuel-fangio.6SSng3B5E6j6pxPNbyqQIv), [Prost](https://www.formula1.com/en/information/drivers-hall-of-fame-alain-prost.6xkomcqkRL5K0HgmPX4zAH), [Vettel](https://www.formula1.com/en/information/drivers-hall-of-fame-sebastian-vettel.GBy6vPkxKOKUV89QOhZe5), [Verstappen](https://www.formula1.com/en/information/drivers-hall-of-fame-max-verstappen.2DttvntAuFvHYrBY2tV8fN), [constructor guide](https://www.formula1.com/en/latest/article/the-beginners-guide-to-the-f1-constructors-championship.66nTfWSqrUYv3bnbosPkHV). Accessed 23 Oct 2026.

Wallpapers reuse landscape AI concepts already in the project. Phone crops are previews, not new approved production exports. Each has a usage link; an independence notice does not grant rights. [F1 rights guidance](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt). Portrait/emblem credits and pending permissions remain in the [existing asset register](../28-standings-identities/asset-credits.md), [photo credits](../25-screen-consistency-polish/asset-credits.md) and [portrait credits](../21-home-refinement/asset-credits.md).

## Checks and files

All **6,410 pre-existing nodes** remain unchanged in the audit, including child order and attributes. No new visible text overflow was found. The four-card grid wraps into two columns, longer FAQ text is separated from metadata, and representative navigation/overlay links were inspected structurally. No live-device/backend test is claimed.

`figma-state.json` records IDs, audits and limitations; `sources-and-assets.json` records facts and assets. `previews/` contains PNGs, `exports/` native vector PDFs. `layout-spec.json` preserves the initial plan; final Figma geometry and linked states take precedence. Run `build-review.py` to rebuild the review gallery and grouped PDFs from saved exports.

