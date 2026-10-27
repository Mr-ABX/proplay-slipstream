# Slipstream — social kit / batch 6

Built **24 October 2026** in **Slipstream Initials - (Refreshed 01 | Team File)** using Figwright. Page: **Final Designs/Systems**. Find sections **18–21**. No existing design was moved or edited.

Open **review-gallery.html** to review the artwork. The three PDFs group the same masters by format.

## What is ready

**Eight template families × three sizes = 24 editable Figma components.**

| Family | Main use |
|---|---|
| Weekend guide | Event, dates, explicit timezone and session rows |
| News update | One confirmed useful update, image and source |
| Result summary | Session/date, leading positions, published-status context |
| Driver spotlight | Portrait, identity and one useful focus; replace content for a team variant |
| Carousel cover | Clear question and recognisable series opening |
| Explainer slide | One idea with a native editable diagram |
| Closing CTA | Save/follow/question; one next action |
| Reel cover / product | One benefit and a labelled Slipstream design preview |

Sizes: **1080×1350**, **1080×1080**, **1080×1920**. They are our authoring recommendations, not claims of universal official platform limits. The square education variants stand alone for WhatsApp; portrait/vertical cover, body and end layouts form a three-part series. A static Reel cover is not a finished video.

The kit uses **Manrope, Inter and #FB010B**, dark backgrounds, off-white editorial variants and natural-light imagery. Text, diagrams, shapes, sources and branding are native layers. Photos and the app screenshot remain image fills. Headline, label, source, detail and sequence fields are exposed where relevant; vertical masters include a hidden working-guide switch. Hidden grids/crop guides are not exported and are not official platform safe zones.

## Research that informed the design

- Accessible first-party F1, Formula Dream and Formula Neon websites informed the hierarchy: one subject, a concise headline and useful information. Their artwork was not copied. [F1](https://www.formula1.com/), [Formula Dream](https://www.formuladream.app/), [Formula Neon](https://www.formula-neon.com/).
- Instagram feeds and several official Help/specification pages were blocked during research. No claim of a current post-by-post audit, official specification certification or proven virality is made. See `research/` for attempts, dates and exact limits.
- WhatsApp supports channel broadcasts with images, text and links. Use a concise native caption/direct link rather than relying on a carousel swipe or “link in bio”. [Official Channels introduction](https://blog.whatsapp.com/introducing-whatsapp-channels-a-private-way-to-follow-what-matters), [current Channels page](https://www.whatsapp.com/channels).

## Use it quickly

1. Duplicate an instance of the desired size. Keep the masters intact.
2. Edit its content fields; session/result rows remain directly editable text. Keep headlines to 2–3 short lines and source lines readable.
3. Replace image fills, check the crop, and retain the correct creator/licence/source. The supplied preview photos are archival and the circuit image is an AI concept.
4. Export **PNG at 1×**. Use the Instagram or WhatsApp caption and alt-text seed from `caption-pack.json`.
5. Refresh facts, permissions, link destinations and native upload crops before publication. The example artwork uses a **23 October research snapshot**, not a live feed. Friday sessions in the full Austin schedule have already elapsed by the build date.

Suggested starting rhythm: around **three useful feed items per week**, with timely race updates only when valuable. This is a manageable hypothesis, not an algorithm rule. `content-workflow.md` explains the source → review → publish → measure process. No posts have been scheduled, published or sent; Buffer context was read locally only.

## Files and checks

- `figma-state.json` / `component-api.json`: IDs, component properties, styles, variables and audit.
- `previews/`: actual PNG exports. `exports/`: native vector PDFs. Grouped PDFs preserve vector text/shapes; photos remain raster.
- `caption-pack.json`: eight Instagram/WhatsApp caption pairs, alt-text seeds, sources and refresh status.
- `asset-credits.md`: image provenance and publication checks.
- `research/`: first-party reference and platform findings, with access limits.
- `layout-spec.json`: authoring geometry; final component IDs are in `figma-state.json`.

All **10,773 pre-existing nodes** remained unchanged in the preservation audit. No new text-box overflow or overlapping sibling text was found. A separate instance was used to verify a headline override. Native account/composer upload and real video production were not performed.
