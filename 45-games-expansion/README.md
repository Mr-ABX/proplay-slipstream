# Slipstream — six-game arcade

27 October 2026. Built after verifying the original private GitHub backup: all 924 files were present and the remote main commit matched local main.

## Open and play

**Recommended:** double-click **../games/Run-Slipstream-Arcade.command** on macOS. It starts a local-only preview at `http://127.0.0.1:8787/games/index.html` and opens your browser. Leave that terminal running; Ctrl+C stops it. Python 3 is required, but the server uses only its standard library. If that port is occupied, run `python3 serve.py --port 8788` from this folder.

You can also open **../games/index.html** directly. Every game HTML embeds its own scripts, styling and fonts, so it can run offline. Browser handling of file-URL storage differs; use the launcher for one consistent origin and shared local scores. The landing page links to the game files, so share the games folder with it when sharing the whole experience.

## The six games

| Game | Short loop | Local score |
|---|---|---|
| Lights Out | Five staged lights, random hold, then react. Existing engine preserved. | Median milliseconds; arcade board requires all five clean starts. Mixed runs remain in its separate recent history. |
| Grid Pulse | Match a symbol across six tiles; hold on designated signals. Twelve signals per run. | Total reaction time plus penalties; lower wins. Today's seeded sequence can be practised repeatedly. |
| Paddock Words | Original racing clue, four-to-seven-letter answer, five guesses. Daily UTC puzzle plus separate practice. | Guesses to solve; only solved words enter the board. Daily completion survives reload without duplicate submission. |
| Apex Switch | Move between three lanes through open gates. Thirty seconds, or until a collision. | Gates cleared; higher wins. |
| Pit Stop Rhythm | Stop the marker near the target for each of four wheels. | Up to 400 precision points. |
| Flag Sprint | Ten timed flag questions with explanations. | Accuracy first: 1,000 per correct answer plus up to 100 speed bonus. |

All are original Slipstream web prototypes, not native Flutter releases or professional-driver training. The word list has 26 starter entries and the quiz has ten questions; expand and editorially review them for a long-running public product. Names have not undergone trademark clearance.

## Leaderboard — what works and what remains

**../games/leaderboard.html** works now with separate game, mode and UTC-date filters, empty states and confirmed local-history deletion. It uses only actual runs in the current browser. There are no invented users or global ranks. Up to 300 results are retained. If storage is blocked/full, new game results fall back to session memory; they will not reliably persist across pages or reloads.

**A shared all-player leaderboard is not connected.** The present scores are client-controlled and inspectable; do not use them for prizes or claim anti-cheat protection. Online competition needs server-issued run IDs/seeds, versioned per-game rules, appropriate result/event checks, identity/privacy/deletion controls, rate limits, and abuse handling. Timing scores also differ by device/input, so server validation cannot make all hardware equivalent. Keep daily competitive attempts separate from practice, hints and rewarded continues. Do not combine incompatible game units into an overall “best player” total without a deliberate scoring design.

The updated **../44-interactive-launch/index.html** now has six game cards, hub links and a Leaderboard route. Its embedded Lights Out still works. The other five games are sibling standalone files, not secretly embedded remote services. No public website or server has been deployed.

## Ads and team radio

Read **research/admob-and-team-radio.md** for the concise sourced answer. Website AdSense approval is not the general prerequisite for AdMob, but publisher/account issues, app verification, readiness, SDK integration, privacy choices and production checks still apply. No ads, analytics or rewards SDK has been connected. Real team radio needs an appropriate licence and underlying-rights clearance; no audio has been downloaded or included.

## Native app next

The games can later be hosted as local WebView assets or ported into Flutter widgets. Shared app/web accounts and online ranking will need a real backend; localStorage is not an account. Test real iOS/Android input, safe areas, font scaling, pause/resume, memory and accessibility. Let the native host own rewarded-ad lifecycle and reward confirmation. Native app-screen/Figma design is the next phase, following the user's request to finish games first; no main app designs were edited here.

## Source, checks and preservation

- **../games/shared/core.js** — original clue/quiz data, repeatable seeds, scoring and guarded local results.
- **../games/shared/app.js / arcade.css** — original interface/game implementations.
- **build.py** — generates standalone pages and adds a local-board bridge to the preserved Lights Out engine.
- **tests.cjs / unit-results.json** — 26 core checks, including duplicate-letter feedback, score bounds, ranking direction, deduplication and storage failure.
- **browser-qa.cjs / browser-results.json** — complete game flows, daily restore, a real 30-second Apex run/collision, local filters, deletion, keyboard input, timed cancellation and 320/390/768/1440 px overflow checks. Zero browser errors or external runtime requests in the recorded pass.
- Existing Lights Out engine tests: 22 passed after integration.
- **previews/** — automated QA captures. Scores in these captures are generated by test inputs, not real player benchmarks or proof of community activity.
- **research/game-sources-and-originality.md** — primary source links, asset notes and the FIA PDF access limitation.

The local server binds only to 127.0.0.1, serves the game HTML and landing preview, and rejects private research paths and directory listings. It is a preview convenience, not a production hosting or score API.

No new generated images, paid resources, ad accounts, licensing requests, public deployment or Figma changes were made. Earlier exports remain preserved; Git records the new prototypes and landing changes.
