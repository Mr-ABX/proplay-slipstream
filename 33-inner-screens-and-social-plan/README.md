# Slipstream — inner screens and social kit plan

Update: [Step 0 and the four-screen profile review batch are built](../34-profile-review-batch-1/README.md). [Step 2 — race/calendar](../35-race-details-calendar-batch-2/README.md), [Step 3 — news/ads](../36-news-reader-and-native-ads-batch-3/README.md), [Step 4 — wallpapers, records and utility views](../37-more-utilities-and-header-tests-batch-4/README.md) and [Step 5 — policies, recovery and handoff](../38-policy-edge-states-and-handoff-batch-5/README.md) are built for design review. [Step 6 — social templates](../39-social-kit-batch-6/README.md) are now built for review (24 October). Policies remain drafts pending real operator/data facts; further profile tabs remain deferred. [Current checklist](../38-policy-edge-states-and-handoff-batch-5/PLAN-STATUS.md).

Planning date: **23 October 2026**. Target reported by the user: **Slipstream Initials - (Refreshed 01 | Team File)**. Figwright confirms the active page is **Final Designs/Systems**; it does not return the file title or key, so that title is user-supplied. This is the copied team file, with new node IDs. Do not reuse private-master IDs.

Existing refreshed Home and News frames were visually inspected. No existing design was edited in this planning pass. New sections are at x=15700, about 1,837 px beyond the previous rightmost artwork:

- `38:3037`: **07 / NEXT SCREENS — Scope & planning**; boards `38:3039`, `38:3040`.
- `38:3038`: **08 / SOCIAL KIT — Planned templates**; board `38:3041`.

These are planning boards, not completed inner screens or social templates. Manrope / Inter / #FB010B remain the approved foundations. Branding content remains subject to the user's review.

## Count: 20 destinations, 7 extra tab views, 5 shared patterns

These counts describe the proposed scope, not an implementation estimate. Many destinations share one template.

| # | Destination | Main purpose |
|---|---|---|
| 1 | News article | Title, source/date, hero, readable body or editorial summary, save/share, original-source link |
| 2 | Source-post detail | Account/source, timestamp, permitted media/text, original-post link; conditional on actual licensed feed support |
| 3 | Driver profile | One shared destination from Home, Standings and favourite-driver selection |
| 4 | Constructor profile | Team identity, season performance, drivers and team facts |
| 5 | Upcoming race detail | Next session, local time, reminders, weekend agenda, circuit information |
| 6 | Completed race detail | Results first, then weekend sessions and circuit information |
| 7 | Wallpaper gallery | Tags, preview thumbnails, credit/usage link per asset |
| 8 | Wallpaper preview | Bounded larger preview, licence summary, credit and permitted save/download action |
| 9 | Appearance | Current supported theme choices; do not imply an unbuilt light theme exists |
| 10 | Saved stories | Saved articles, remove/undo, useful empty state |
| 11 | Favourite-driver picker | Search/choose/change; profile is destination #3 |
| 12 | Favourite-team picker | Choose/change; profile is destination #4 |
| 13 | All-time records | Metric selector, driver/constructor tabs, era and source context |
| 14 | Notifications | Home bell destination: reminders and important app updates, with settings entry |
| 15 | Calendar | Month + selected-day agenda; session tap opens race detail |
| 16 | Help and feedback | FAQ/contact/report form, confirmation inline |
| 17 | Privacy | Readable policy template and privacy-choice entry |
| 18 | Terms | Same readable legal template |
| 19 | Disclaimer and credits | Independence notice, data/content sources and asset-specific credits |
| 20 | About | Operator/app identity, version and support links |

**Seven extra tab views:** driver Results, Qualifying, Compare, Career (4); constructor Results and History (2); constructor records (1). Overview is already counted in the base profile. Qualifying/compare/history are later-stage designs if the available data supports them.

**Five shared patterns:** full native ad, compact native ad, saved/undo snackbar, inline feedback, wallpaper rights-details sheet. Ads also need a placement example inside the existing News layout; that is a state of an existing screen, not another destination.

**System/provider handoffs:** share sheet, store rating, external map and ad-consent UI. Use actual platform/provider behaviour; do not invent four more bespoke screens. Opening an original news source is another external action. Reuse the existing reload state after verifying it; no duplicate loading animation.

## Interaction decisions

### Driver and constructor

Home and Standings open the **same driver profile**, preserving the previous context on Back. Use a restrained identity banner, back/share, favourite control, season position/points, a small group of useful stats, recent form and a compact facts card. Put nationality, date of birth, code, number and team in the facts card rather than scattering them through the page.

Start with **Overview / Results / Career**. Keep qualifying and comparison available in the full plan, but avoid five competing tabs before confirming their value and data. Distinguish season versus career totals, sprint versus Grand Prix statistics, and DNF/DNS versus zero. Championship progress is a real time series only when the source supports it; otherwise omit the chart rather than inventing points. Define average finish and any championship-gap calculation.

Constructor pages share the profile shell and typography, but show team points, its driver pairing and contribution, team results and history. They should not reuse driver-specific fields such as date of birth. The shared shell provides consistency; different information hierarchy provides relevance.

### Race and calendar

Upcoming leads with next session + viewer-local time + reminder. Completed leads with final classification/podium and race-result status. Use clear text labels and hierarchy, not colour alone, to distinguish them. Retain the same circuit block, session list and map entry. Show provisional/corrected results when the provider supplies that status.

Use the Home calendar icon for a dedicated month + agenda page, with optional date-picker sheet. A calendar date should expose sessions; choosing a session opens its race detail. Display the timezone explicitly. “Open in maps” should use a circuit address/link; it does not require continuous location access.

Circuit length/laps and any pit information must come from supported data. Do not invent certification or imply FIA approval. Maps, telemetry, radio, imagery and timing each need their own coverage/permission check.

### News and ads

The reader uses generous body text and a clear source/date, not the dense typography of a standings row. Display a full article only with appropriate content rights. Otherwise show an original editorial summary and a prominent original-source link. A source-post detail is conditional; it does not automatically introduce user posts, comments, likes or moderation features.

Native ads should match the spacing of the feed while remaining clearly identifiable as ads: visible **Ad** attribution, advertiser identity, media/headline/CTA as supplied, and a reserved unobscured SDK AdChoices area. Do not make them look like editorial stories or navigation. AdMob specifies a minimum 15×15 px attribution badge; implement the exact chosen SDK/network requirements. Initial placement hypothesis: after several useful stories, with no forced full-screen ad at article open; test spacing/frequency rather than claiming a revenue optimum. [Google AdMob native elements](https://support.google.com/admob/answer/6239795?hl=en-GB).

Use quiet inline feedback for persistent issues and a brief snackbar for a reversible action such as Save/Undo. A toast/snackbar is app feedback, not a “micro ad.” Avoid stacked alerts and disruptive success popups.

### Wallpapers

Gallery tags lead to a larger **bounded preview**, not an automatic full-resolution download. Each item needs a readable muted credit/usage link, while the preview gives the full licence/source and permitted uses. Do not make legally relevant text so faint it becomes unreadable.

A generic disclaimer does **not** grant copyright, trademark, image or redistribution rights. Hide/disable Download until the asset's redistribution permission is confirmed; the asset register must decide eligibility. F1's own guidance places restrictions on app use of its IP and commercial use of substantial timing/statistics data. [F1 public guidelines](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt).

## Build sequence

0. Establish local text styles and variables in this team file: Figwright currently reports zero local styles and zero variable collections, despite the visible copied system. Inspect local component dependencies before creating new instances. Preserve existing frames.
1. Driver Overview + Results, then constructor Overview + Results. Review this small batch before expanding the remaining tab views.
2. Upcoming/completed race details + calendar, using one shared data model.
3. News reader/source post + two native-ad patterns and feed-placement example.
4. Wallpaper gallery/preview + all-time records + saved/favourite/settings/support routes.
5. Policy content, edge states and click-through handoff checks.
6. Social templates after profile/race identity blocks are stable; prepare the content schedule in parallel.

First design sample: **Driver Overview**, with real supplied data or clearly labelled illustrative values. Reuse the team file's palette, curves, cards and typography. No asset generation is needed for planning.

## Social kit: 8 masters × 3 ratios = 24 layouts

Masters: weekend guide; verified news; result summary; driver/team spotlight; carousel cover; information slide; carousel closing CTA; Reel cover/feed teaser.

Chosen working canvases: **1080×1350**, **1080×1080**, **1080×1920**. These are recommended production formats, not an exhaustive statement of platform limits. Portrait/square images can also serve the WhatsApp channel. A static Reel cover is not a finished video. Meta recommends 9:16 video and keeping key material in safe areas for Reels; preview the actual export/crop in each destination. [Meta Reels creative guidance](https://www.facebook.com/business/ads/facebook-instagram-reels-ads).

Keep original editable text, media slots, repeatable headings, source/date fields and one action per layout. Use charcoal/off-white balance, restrained red, short headlines and the same Manrope/Inter pairing. Keep carousel pages in a consistent ratio; use the last page for one next step. Keep Reel cover titles clear of UI and profile-grid crops. Content quality and distribution need testing; a clean look alone does not guarantee virality.

Starter race-week rhythm: Tuesday explainer, Thursday weekend guide, Saturday qualifying summary, Sunday race recap. Repurpose two topics into short Reels. WhatsApp receives the schedule and the two result summaries, with concise text and useful links. Off-week content substitutes evergreen explainers. Track saves/shares, channel link clicks and useful app visits; do not judge success solely by views. This is a starting experiment, not researched optimal posting frequency.

## Legal/content package: six drafts + one operational register

Drafts to prepare: privacy notice; terms of use; independence/data disclaimer; wallpaper/content usage notice; copyright complaint/takedown procedure; ads/tracking disclosure and consent microcopy. Maintain a separate asset/data-source register with owners, source URLs, licences, attribution, redistribution permission and expiry where applicable.

Release-ready text needs the operator's legal identity/contact, markets, age policy, actual data flows, accounts, SDKs, ad network, analytics/crash services, retention/deletion processes and rights permissions. Do not invent these facts or label a UK procedure “DMCA-compliant” without confirming the applicable process. ICO says notices need contacts, data categories, purposes/lawful bases, sharing, retention and rights; its current guidance notes it is under review. [ICO notice guide](https://ico.org.uk/for-organisations/advice-for-small-organisations/privacy-notices-and-cookies/how-to-write-a-privacy-notice-and-what-goes-in-it/).

Candidate independence microcopy for review: “Slipstream is an independent motorsport companion. It is not affiliated with or endorsed by Formula 1, the FIA or any team. See individual asset credits and usage terms.” This describes independence; it is not a licence or a guarantee against claims.

## Research notes and limits

- [Formula Dream product site](https://www.formuladream.app/): inspected its first-party description and content/race-centre structure. Treat its scale/performance claims as promotional, not audited. Use its fan-task grouping as inspiration, not its feature volume or exact visual assets.
- [Official driver page](https://www.formula1.com/en/drivers/lando-norris): reference for separating season stats, career stats and biography. Do not copy its text or bulk data into Slipstream.
- [Official race calendar](https://www.formula1.com/en/racing/2026): reference for round/date/result hierarchy and calendar entry. No data-feed licence inferred.
- [Purple Sector Play listing](https://play.google.com/store/apps/details?id=com.purplesectorclub): fetch returned 503 this pass; no claim of a fresh in-app audit.
- Instagram profiles for F1, Formula Dream and Formula Neon were inaccessible (429/fetch/cache failures). No post-by-post visual or performance audit completed. “Everything Formula” needs the exact handle; the attempted inferred URL was not verified.

The legal package and templates above are planned work. No policies have been published, no social accounts contacted and no client-facing posts sent.
