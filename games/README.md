# Slipstream / Play

Open **index.html** for all six games, or double-click **Run-Slipstream-Arcade.command** on macOS for a consistent local browser origin. **leaderboard.html** shows this browser's completed runs only; it is not an online/global leaderboard.

Games: Lights Out, Grid Pulse, Paddock Words, Apex Switch, Pit Stop Rhythm and Flag Sprint. Each game folder has a self-contained **index.html** with keyboard/touch controls. No ad SDK, online account or radio feed is connected.

Full scope, sources, verification and next native-app steps: **../45-games-expansion/README.md**. Original shared source: **shared/**. Regenerate the pages with `python3 ../45-games-expansion/build.py` from this games folder. Existing Lights Out has its own engine tests and README.
