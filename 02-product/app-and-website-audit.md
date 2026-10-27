# Formula Fam and ProPlay — product and positioning audit

Research date: 7 October 2026. Verdict: the supplied app has a coherent visual foundation, but the evidence currently supports a race companion, not a differentiated community business. Build and measure one useful repeat behaviour before expanding features or marketing claims.

## Method and limits

All twelve supplied screenshots were inspected. This is a screenshot-based heuristic review, not a usability study, accessibility certification, code review or working-app test. The website's homepage and Apps page were inspected live in a browser. The Google Play internal test link could not be publicly fetched. Items labelled “check” describe verification work, not confirmed defects.

## What the screens actually show

| File | Visible content | Evidence and implication |
|---|---|---|
| screen-01 | Light home, Singapore weekend, countdown, news carousel, leading drivers | Race utility and editorial aggregation dominate. Session/time presentation needs clarification. |
| screen-02 | Home lower section, teams, wallpaper promotion, Records cards | “Records” contains current season leader/calendar information; the category label does not fit all content. Official F1 logo visible in wallpaper promotion. |
| screen-03 | Splash/app icon, stylised black F on white tile | Abstract motorsport letterform; resemblance alone does not establish infringement. Have branding reviewed alongside the other assets. |
| screen-04 | News feed, category tabs, cards, bookmarks/share controls | Card text truncates; news/video formats mix in one feed. No comments or user posts visible. |
| screen-05 | News hero takes much of the viewport | Strong photography, but the top image delays access to the wider feed. |
| screen-06 | Constructor standings, coloured cards and team logos | Legible ranking hierarchy; substantial vertical space per row limits scanning. Logo permissions need evidence. |
| screen-07 | Upcoming races, next-race card, remaining schedule | Singapore dates visible; month-crossing Mexico date renders “30–1 NOVEMBER,” which is ambiguous. |
| screen-08 | Driver standings with helmets | Leading name truncates to “Andrea Kimi An…”; image rights and name display need attention. |
| screen-09 | Previous races | Bahrain-in-Malaysia appears in the screen. It should be checked against current sources rather than rejected using an old calendar. |
| screen-10 | Dark home | Light/dark structure is consistent. No actual contrast measurements taken. |
| screen-11 | More, theme, saved stories, favourite driver/team, all-time records | Formula Fam name visible. Personalisation entries are visible, but their functioning and notification consequences are untested. |
| screen-12 | Dark home lower section | Wallpaper logo and dense lower utility blocks repeat the same prioritisation/rights issues. |

Original filename mappings are in `assets/app-screenshots/manifest.json`. Open the corresponding JPEG when discussing a finding; these observations refer to that exact image, not an unspecified production version.

## What works

The bottom navigation is stable across screenshots and uses text labels. Race, news and standings categories are easy to recognise. Typography and card structure are largely consistent, team colours help recognition, and both themes exist. Saved stories and favourites could support a personal value proposition. These are useful foundations; they do not prove customer demand or functional reliability.

## Highest-priority changes and checks

| Priority | Finding | Proposed action | How to accept it |
|---|---|---|---|
| P0 before commercial release | F1 wallpaper logo, team badges, helmets, news photos and video-related images are visible; permission unknown | Inventory each asset/provider. Remove or replace items lacking an adequate permission basis; get commercial-use review. | Rights register connects each released asset/data source to permission, allowed territory, retention and expiry. |
| P0 release check | Source/freshness and schedule timezone are not clear in shown views | Label timezone beside schedule, expose data update time, distinguish stale/cached data and revalidate changed events. | Verify UTC, Europe/London and Asia/Karachi, device timezone changes, daylight-saving transition, delayed feeds and cancelled/rescheduled sessions. |
| P1 | “Next Session” reads “Race Weekend,” with Friday 12:00, while a separate race card reads Sunday 12:00 | Show exact next session name, local start time and timezone; retain weekend dates separately. | Tester identifies the next actual on-track session and when it starts without interpreting generic labels. |
| P1 | No visible community action despite community ambition | Choose whether launch is companion-first or a small social pilot; align copy accordingly. | Website, store description and actual first-use experience make the same promise. |
| P1 | Two news screenshots show different carousel placement/size | Confirm whether this is scroll position or variant, then test a compact hero against the current layout. | Users can find a chosen recent story quickly; no unexplained hero reflow or lost position. |
| P1 | News categories include overlapping editorial/source concepts and partially clipped final tab | Separate useful filters: Latest, Following, Explainers; label story format and original source. | Six to eight testers correctly predict what each filter shows. |
| P1 | Driver name and headlines truncate important content | Let names wrap or use a consistent preferred display name; provide full headline access. | Long names and 200% text sizes remain readable without hiding essential identity/action. |
| P1 | “30–1 NOVEMBER” hides the start month | Format “30 Oct–1 Nov” and include year where relevant. | Cross-month and cross-year dates are unambiguous. |
| P2 | Records group contains current leaders and season rounds | Rename to “Season at a glance”; place all-time records separately. | Labels match the content users find after tapping. |
| P2 | Large standings rows and repeated home blocks | Test compact standings, keep full details on drill-down. | Users compare five drivers without excessive scrolling; touch targets remain adequate. |
| P2 | Wallpapers promoted before demonstrated core value | Move to optional personalisation, subject to rights clearance. | Core weekend task remains above secondary decoration. |

“P0” denotes a proposed release gate, not a confirmed legal violation or code defect. Functional severity depends on testing.

## A concrete schedule check

The official Singapore event page shows the race at 12:00 UTC on 11 October 2026. That corresponds to 13:00 UK time (BST), 17:00 Pakistan time and 20:00 Singapore time. The screenshot displays 12:00 with no visible timezone label. It may be intentionally showing UTC; without the app/device setting we cannot call it an incorrect conversion. The official page lists first practice at 08:30 UTC on 9 October; the screenshot's generic Friday 12:00 “Next Session” is not sufficient to identify that session. Check the underlying model, not only the label. [Official event schedule](https://www.formula1.com/en/racing/2026/singapore)

The leading values shown—Antonelli 320, Russell 236 and Mercedes 556—match the official driver/team pages retrieved during this research. This spot check does not validate every row, session or historical result. [Antonelli](https://www.formula1.com/en/drivers/kimi-antonelli), [Russell results](https://www.formula1.com/en/results/2026/drivers/GEORUS01/george-russell), [Mercedes](https://www.formula1.com/en/teams/mercedes)

## Branding and rights

Red accents, black headings and cards are common patterns; this review cannot establish that the UI was copied from the official app. We did not conduct a complete side-by-side comparison. The visible official F1 logo in a wallpaper tile is a more concrete rights-review issue than general colour resemblance. F1's guidelines restrict commercial branding use and distinguish editorial description from app branding; an unofficial disclaimer does not itself grant permissions. See the legal report for the rights-holder source and required review.

The preferred visual direction is an independent identity: own wordmark and type system, a non-official primary accent, restrained team-colour accents, readable data and original editorial graphics. Choose exact colours after contrast testing, not because colour alone solves legal or differentiation concerns. Keep familiar navigation patterns where they help usability. Do not spend weeks repainting every screen before fixing the product promise and rights.

## Recommended information architecture

For a companion-first beta:

1. **Weekend:** exact next session, local time, spoiler control, a short original briefing and following preferences.
2. **Following:** selected driver/team stories, clear source and outbound article access where permitted.
3. **Season:** calendar, standings and results, with data source/freshness.
4. **Saved:** saved stories and briefings.
5. **Settings:** reminders, timezone, appearance, privacy/support and account controls if accounts exist.

This is a proposed structure, not a demand to implement five new tabs. Prototype a small number of changes first. A genuinely social version needs a clear place for groups, discussions or shared participation; bolting chat into More is unlikely to establish a repeat social habit.

## First-use journey to validate

Show useful weekend information without forcing registration. Ask for favourite team/driver only when the benefit is clear. Offer separate reminder and spoiler preferences. Request notification permission after a user chooses a useful alert, then honour it. If accounts are unnecessary for the initial utility, avoid adding them solely to count registrations. If accounts are needed later, design deletion and data handling at the same time.

Prototype copy, subject to capability validation:

- “Your race weekend, in your time.”
- “Choose your driver and team for a shorter, more relevant briefing.”
- “Remind me before qualifying” with a clear lead-time setting.
- “Hide results until I’m ready” only if spoilers are hidden across feeds, notifications, widgets and shared previews.
- “Updated [time] · Times shown in [timezone].”

Avoid promising live video, exclusive licensed timing, the fastest news or an established community without evidence.

## Website positioning

The live homepage gives agency buyers a services pitch while the Apps page offers two sports products. This can support a hybrid company, but your discussion reportedly chose publishing. Resolve that decision before rewriting the website. Current public wording is evidence of positioning, not proof that the entity is incorporated or authorised in the UK. [Homepage](https://www.proplayapps.com/), [Apps](https://www.proplayapps.com/apps.html)

For a publisher focus, propose a short homepage with one portfolio promise, actual product stage, clear product pages, a beta signup/contact route and legal entity information. Lead with Formula Fam's specific user benefit; treat ProPlay as the publisher endorsement. Hide agency lead generation only if the founder actually chooses to stop offering it. Do not invent customers, testimonials, download counts, offices, licensed affiliations or outcomes.

Example publisher copy: “We build independent sports apps for the moments fans return to.” Product subheading: “Formula Fam helps you plan your race weekend and follow the stories you care about.” Mark “In beta” where accurate. Before release, verify trademark/name clearance, explanation of independence and operating entity disclosures.

## Technical and operational evidence required

Ask the development lead for the data/API provider list, licences, cache/update policy, timezone conversion rules, supported devices, release process, push-provider setup, crash reports, event dictionary, access controls and backup/rollback arrangements. OpenF1's public website describes its tiers as personal use and says other uses need licensing discussion; its paid sponsor access should not be assumed to clear commercial redistribution. It may be a technical option only after the rights and terms are resolved. [OpenF1](https://openf1.org/)

Before public beta, test missing internet, offline reopening, slow image/feed loading, failed API calls, background/foreground transitions, favourite changes, notification deep links, duplicate alerts, long text, screen reader labels, text scaling, deletion if accounts exist, and a feed source disappearing. Technical success is only one gate; useful repeat behaviour is the other.

## Recommended next decision

Keep the working foundation. Establish trust, legal use and one recurring fan benefit. Treat community mechanics, paid plans and broader sports expansion as experiments that earn their place through evidence.
