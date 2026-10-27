# Slipstream — companion, play and store-media concepts

Updated by [batch 45](../45-games-expansion/README.md): the landing now links all six original web games and the working local leaderboard. The original store concepts remain preserved. Only Lights Out is embedded directly in this HTML; share the sibling `games/` files for the other games and scoreboard.

Prepared 27 October 2026. Everything in this batch is local and reviewable; nothing has been published. Earlier app/Figma designs are preserved.

## Open these first

- **index.html** — single-file React/Motion landing page. Double-click it, or run **Open-Slipstream.command**. Images, fonts and the game are embedded; no server or Internet connection is needed.
- **store-concepts/six-panel-exact-ui-overview.png** — six-panel store campaign using the actual app UI. Individual portrait PNGs and an editable HTML composition are in that folder.
- **../games/lights-out/index.html** — working standalone reaction game. **Run-Lights-Out.command** in that game folder is the macOS launcher.
- **research/interactive-tools-traffic-and-rights.md** — short evidence and rights brief with direct sources.

## The direction to test

**Plan the weekend. Follow the grid. Play between sessions.**

Keep the useful race companion as the main offer. The reaction game is a low-friction reason to visit between races; wallpapers add personalisation. This is a positioning hypothesis, not a unique moat or evidence that games will generate app revenue. Formula Dream already combines a companion with games and tools.

The six concepts progress through: companion → schedule → standings → personalisation → wallpapers → game. Use panels 1–4 for a shorter campaign if the last two features are not in the release. Panels 5–6 clearly identify concepts/planned app integration. The same story can serve both stores; final upload sizes and screenshots must match each platform and the submitted build. These are creative review assets, not submission-ready evidence of released features.

## What works now

The landing page has responsive desktop/mobile layouts, original tilt/reveal effects, app preview tabs, keyboard controls, light/dark previews, wallpaper preview dialogs, a playable embedded game, full-game opening and offline-game download. The game has five attempts, random light-out delay, false-start detection, valid-time median/best, local history, reset and interruption handling. It works with touch/pointer and Space. It is casual play, not calibrated driver training.

No analytics, email collection, live sports feed, store download URL, wallpaper download or global leaderboard is connected. App screenshots contain sample content. Public release/store links remain to be confirmed, so the page uses working preview/play actions instead of invented download destinations.

## What the research says

Formula Dream's current Games page lists **Grid Rush** and **Pit Word**. Grid Rush describes 25 signals on a changing-rule 3×3 grid; our original five-light challenge has its own code and presentation. [Games](https://www.formuladream.app/f1-interactive/games), [Grid Rush](https://www.formuladream.app/f1-interactive/games/grid-rush).

**Traffic is unknown.** We did not obtain verified visits, retention, installs or game revenue for those tools. Their presence on the site is not proof of successful acquisition. Test Slipstream across two race weekends: game starts → completed runs → return visits → qualified app/beta clicks → activation. Track source and country only after choosing an appropriate consent/privacy setup. Establish a baseline before promising numeric results. The current prototype does not send those events to a server.

**Team radio is not automatically free to reuse.** F1 asserts audio/video rights. Attribution, a disclaimer or an API subscription does not by itself grant publication rights. Current OpenF1 access terms distinguish personal use and licensing discussions; clear commercial display, caching, redistribution and any underlying media rights in writing. No radio or competitor model was downloaded into this prototype. [F1 guidelines](https://www.formula1.com/en/information/guidelines.4EOKE9RRqevL4niTK9kWyt), [OpenF1](https://openf1.org/), [UK copyright reuse guidance](https://www.gov.uk/using-somebody-elses-intellectual-property/copyright).

## Small next release

1. Validate this game with a small group on actual phones; compare repeat play and app interest, not “F1-driver speed” claims.
2. Confirm shipped app scope and public store/beta URLs, then replace preview CTAs and sample screenshots.
3. Confirm rights for the existing app photography, helmets, logos and supplied art before public advertising. AI-generated art is illustrative and is not a legal clearance certificate.
4. Later: an original flag/rules quiz, or a hypothetical pit-stop decision puzzle. Prefer one useful, maintained tool over a large menu. Defer radio archives, live telemetry visualisers and branded 3D cars until licensing and operating costs are resolved.

For Flutter, the game can be hosted as a local WebView or its state machine ported into widgets. Recheck real-device input, pause/resume, safe areas, accessibility, storage and app-store scope. A browser score cannot remove device/display/input latency.

## Build, assets and verification

The source is in **src/**; **build.cjs** creates the self-contained HTML with installed React 19.3.0, Framer Motion 12.43.0 and esbuild. Existing dependency packages were used read-only. No installed React Bits/21st component source was found in the checked locations, so the interaction components are original. See **research/component-inventory.json** for local build paths.

**Two images generated, within the requested maximum of three:** one six-panel visual direction and one generic unbranded car hero. Built-in image generation was used. Exact prompts, paths and limitations are in **image-prompts.json**. The separate clean panel exports use actual UI screenshots, not regenerated UI text. The supplied abstract artwork and existing app-image credits retain their original rights status.

**asset-manifest.json** records source images and optimisation. **THIRD-PARTY-NOTICES.txt** includes React, Motion and font licences. The page also embeds licence notices and public asset notes. No private founder/compensation notes are included.

Verified in **qa-results.json**: working page interactions, dialogs/focus return, embedded game, full-game opening, offline download, no horizontal overflow at 320/375/390/768/1024/1440px, reduced-motion mode and standalone portability with network blocked. Zero browser errors and HTTP requests in that run. Screenshots are in **previews/**. The game separately passed 22 deterministic engine tests and its browser smoke checks. Real iOS/Android device verification remains a release task.
