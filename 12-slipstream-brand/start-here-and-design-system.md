# Slipstream — where to start
10 October 2026 · Recommendation for discussion, not a validated demand claim.

## What we learned
Formula Dream advertises a wide product: race data, fantasy, games, feed and community. Its website’s 25M reach claim refers to fans across platforms, not verified app active users or paying customers. Do not use that number as proof that its app is profitable.
Sources: https://www.formuladream.app/ and https://play.google.com/store/apps/details?id=com.formuladream.formuladream

Purple Sector’s own website promotes free widgets, insights, stats and news. Apex premium adds customization, liveries, weather and advanced graphical statistics. This shows a packaging approach; it does not establish sales or profit.
Source: https://purplesector.club/
Google Play direct fetch failed during this review. The website was accessible; an installed-app usability audit has not been performed.

## What to borrow, and what to improve
From your Formula Dream screenshot: dark surfaces, a clear event heading, session tabs and grouped data are useful patterns. The dense table, small labels, multiple accents and promotional game panels are harder to scan. This is a visual assessment of marketing imagery, not a usability test.
For Slipstream: use calmer hierarchy, readable names and numbers, one primary action and limited accent colour. Give live, delayed and stale data explicit labels. Never claim “live” solely because a screen updates.
Purple Sector demonstrates the appeal of glanceable widgets; assess a single next-session widget later rather than promising a full widget suite.
Our proposed difference: “Know when to watch. Catch up without unwanted spoilers.” Test this with fans; it is not yet a proven market gap.

## First release
1. Home: next event and next session, local start time, clear timezone, countdown and reminder.
2. Weekend: complete session schedule; cancelled/rescheduled sessions; results when available.
3. Standings: simple driver and team tables; show last updated time.
4. Catch-up: short original summaries with sources and spoiler controls; hide results on home, previews and notifications consistently.
5. Settings: timezone, reminders and spoiler preference. Browse core information without forcing account creation.

Bottom navigation hypothesis: Home / Weekend / Standings / Settings. Catch-up lives within the weekend; avoid adding a fifth tab prematurely.

## Later, only with evidence
One home-screen widget, favourites and better reminder choices. Test which problem users actually value.
Hold games, reaction training, fantasy, open community feeds, shop and ticket resale. Each adds a separate operation; none is necessary to prove the core weekend experience.
Hold telemetry, driver radio and moving track maps until the developer confirms data reliability, commercial permissions and running cost. Competitor availability is not evidence that our sources permit reuse.

## Design-system sequence
Today: draft dark-theme foundations created in Figma — two collections, 34 variables (17 primitive/semantic pairs), six text styles and an editable specimen.
Next: buttons with default/pressed/disabled/loading states; badges with labels; session row; race card; tabs and navigation; spoiler reveal; loading/empty/error/stale states.
Then: compose Home and Weekend using component instances. Test the small flow before expanding the system.
Use graphite + mint as a draft route, not an approved brand. Colour aliases allow later palette changes without rebuilding every screen.
Flutter source has not been provided. Token names and style scales are proposed; implementation mapping and Code Connect are not complete.

## Practical sequence — estimated, not a delivery promise
Week 1: confirm scope and data source, foundations, component inventory, simple Home/Weekend flow.
Week 2: prototype the core journey and run five short fan sessions. Check whether people find the next session, set a reminder, understand the timezone and avoid unwanted spoilers without help.
Weeks 3–4: developer implementation and another real weekend test if capacity/data allow. Fix schedule accuracy, reminders and failure states before expanding.
Five sessions are exploratory usability research, not statistical demand validation. Choose a release date only after developer estimates.

## Information needed from the client/developer
- Existing Flutter build and current screens; what already works?
- Exact API names, commercial terms, rate limits, delay and fallback behavior.
- First audience/timezone/platform; who approves design?
- Available developer hours and priority for the first release.
- What would count as success after two real race weekends?
Track successful reminder creation, return on another session/weekend, and reported timing/spoiler failures. Install totals alone do not demonstrate usefulness.

