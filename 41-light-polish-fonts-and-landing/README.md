# Slipstream — light polish, type test and landing draft

[Open the visual review](review-gallery.html) · [Plan](PLAN.md)

**All work is in copies.** The original 15,766 working-page nodes remain present and unchanged. One additional source image appeared in the existing artwork section during the session and was preserved. There are no section overlaps; 173 expected prototype destinations were checked.

## Find the work in Figma

| Section | Review |
|---|---|
| **27 / LIGHT MODE** | Seven refined major views: supplied light header art, blush photo fades, darker text/icons, clearer navigation labels and restored team-colour diagonal patterns |
| **28–29 / FIRST RUN** | Dark/light splash, product-preview Welcome, branded completion and quieter setup headers |
| **30 / TYPOGRAPHY LAB** | Six editable specimens plus **Manrope A / Chakra Petch B** dark Home copies |
| **31 / SLIPSTREAM WEB** | Desktop 1440 and mobile 390 landing wireframes, plus decisions/interaction notes |
| **32–33** | Updated supporting picker states, reusable setup headers and responsive handoff |

You selected **Chakra Petch** for the comparison. It is applied to headings in the B copy; Inter body text and the approved app/brand styles remain unchanged.

## Design choices

The supplied silver checkers fit Home, red arcs fit other main headers and light trails fit the splash. No extra AI images were needed. General cards use native pale-red/white fades; standings retain individual team colours and editable bands/lines. Photos are preserved beneath separate overlays. The previous light conversion and onboarding remain available for comparison.

## What responsiveness means here

**A 390-wide artboard does not automatically work on every phone.** Flutter can make the app adaptive using layout constraints, wrapping, scrolling, safe areas and system text scaling. Some inherited metadata is still 8–11 px and needs a readability pass; this is not a completed accessibility/device audit. Suggested later targets: 14–16 body and 12–13 metadata. Check 360/390/430 widths, a 320 stress case, short screens, landscape and 150–200% text. [Official Flutter guidance and font sources](research/fonts-and-responsive-guidance.md).

## Landing direction

Keep one short app-focused page: hero → three benefits → interactive app preview → personalisation → FAQ → CTA/footer. Begin at **ProPlay /slipstream**. Preview-tab swaps, theme previews and expanding FAQs are proposed interactions; the deliverable is an editable wireframe, not a functioning or published website. Confirm release links, availability, pricing and real feature/data coverage before filling the CTA/FAQ. [Formula Dream, Purple Sector, Flighty and Linear reference notes](research/landing-references.md).

[Font shortlist PDF](exports/Font-Shortlist.pdf) · [Desktop wireframe PDF](exports/Landing-Desktop-Wireframe.pdf) · [Mobile wireframe PDF](exports/Landing-Mobile-Wireframe.pdf)

Frame IDs, input provenance, exports and audits are in `design-manifest.json`. Old photo/logo source registers remain linked from [batch 40](../40-light-mode-and-onboarding/README.md). Sample sports content was inherited, not verified as current data.

