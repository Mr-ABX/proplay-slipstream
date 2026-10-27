# Formula Fam — interface direction 02

8 October 2026. New concept, preserving the earlier concept and documents.

## References and evidence limits

- [Formula Dream](https://www.formuladream.app/): visually reviewed its public hero with dark app previews; observed race-centre emphasis and compact data presentation. Public previews are not an installed-app usability audit.
- [Purple Sector](https://purplesector.club/) and its [Google Play listing](https://play.google.com/store/apps/details?id=com.purplesectorclub): reviewed the site, listing and small store-preview imagery. Enlarged screenshot imagery did not load reliably; detailed screen interactions are unverified. Widget/statistics focus is supported by its descriptions.
- [Racify](https://play.google.com/store/apps/details?id=com.iltstudios.racify): consulted its widget-oriented product listing. Clear at-a-glance information is our design interpretation, not a verified usability result.

## What changed

Graphite replaces cream/pastel. One cyan accent highlights actions; timing uses tabular figures. Next session dominates Home, with news and standings on their own tabs. Large touch areas and text labels help navigation. Spoiler settings apply consistently to results/standings in this prototype. Reminder controls are individual and reversible.

Navigation: Home, Weekend, Standings, News, More. Results live inside Weekend. Beginner explanations live under More; add contextual definitions in an implementation. Shop and training are later experiments rather than new main tabs.

## Try it

Open `prototype.html`. Switch tabs; toggle a qualifying reminder; reveal then hide standings; open and save a brief; check the glossary. These interactions are local demonstration behaviour. Refresh resets state. No real notifications, feed, tracking, payments or account system.

The generated board illustrates the visual direction; the HTML prototype is the source for interactions. All event names, times and results are fictional/demo. The board may differ slightly from the prototype. Design colour/contrast, screen-reader behaviour, Android typography, text scaling and device performance need implementation-level checking before release. User friendliness is a hypothesis to test with fans, not proved by appearance.

Verification: JavaScript syntax and logic checks passed for navigation, reminders, spoiler hiding/reveal, saving a brief and the glossary using a minimal DOM stub. Automatic browser opening of the local file was blocked by browser URL policy; visual rendering and real browser interaction were not tested. No workaround used.

Use these original layouts and motifs as a discussion starting point, not copied competitor assets or a complete Flutter handoff. Test three tasks: find next session, set a reminder, catch up without spoilers.
