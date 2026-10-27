# Slipstream — what is done and what remains

Status: 24 October 2026. **Built** means editable Figma design and prepared prototype examples; it does not mean shipped software.

| Step | Status | What is covered |
|---|---|---|
| 0. Design foundations | Built | Local Manrope/Inter styles, colour/spacing variables, component/dependency inspection. |
| 1. Driver and team profiles | Built for review | Driver Overview + Results and constructor Overview + Results; Antonelli/Mercedes examples. |
| 2. Race details and calendar | Built for review | Upcoming US and completed Singapore, selected-day calendar states, reminder example. COTA map preview added in this pass. |
| 3. News and native ads | Built for review | Article guide, original-source post journey, two native-ad patterns and sample feed placement. |
| 4. More / personalisation | Built for review | Wallpapers/previews/usage sheets, championship records, saved/remove/undo/empty, favourites, dark Appearance, notifications and support. Two inner-header options. |
| 5. Policies, recovery and handoff | Built for review | Six policy/source views, seven recovery examples, four handoff sheets, shared state card, click-through links and audit. Legal facts remain placeholders. |
| 6. Social templates | Built for review | [Social kit](../39-social-kit-batch-6/README.md): eight masters in three ratios: 1080×1350, 1080×1080 and 1080×1920 — 24 editable layouts. Instagram and WhatsApp reuse. |

## Still needs decisions or implementation

- Review the new designs and select any visual refinements. The calm gradient is used for utility/policy screens; the supplied image remains for discovery pages.
- Confirm the legal publisher/controller, support/privacy/rights contacts, production SDKs and data inventory; complete and approve the policy text and publish a matching public policy page.
- Confirm commercial data, image, logo and wallpaper permissions. Do not enable unapproved wallpaper downloads.
- Flutter implementation: real API refresh/error logic, offline-storage behaviour, large-text/small-screen checks, accessibility labels, OS share/notification/settings, store rating and actual consent forms.
- Map hosting/provider, production cache/update policy and attribution need a deliberate implementation choice. The design uses a local native map snapshot, not a production map service.
- Complete first-load/refresh implementation checks. A refresh-icon component was found; no complete loading-state frame was found in this pass.
- Figma remains a selected example prototype: other drivers/teams/races need their own data. Combined persistent favourites and typed search are not simulated.

## Deferred, not silently included

Driver Qualifying, Compare and Career; constructor History; extra records metrics; full roster/season data states. These should follow real data coverage and review of the first profile batch. They are not blockers to designing the social kit.

## Find the latest work

Figma sections **15, 15B, 16 and 17**. The COTA map is in the existing **10 / Race Details & Calendar** section. Use `review-gallery.html` for saved previews, or `Slipstream-Step-5-Review.pdf` for a grouped review.

Latest social review: [24 editable templates, caption pack and research notes](../39-social-kit-batch-6/README.md). Next work is review/approved content production and engineering handoff, rather than another mandatory design batch.
