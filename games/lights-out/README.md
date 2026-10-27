# Slipstream — Lights Out

Batch 45 update: [all six games](../index.html) now share a [local arcade board](../leaderboard.html). The reaction engine is preserved. Only five-clean-start runs enter that board; mixed runs remain in the existing recent history. No online ranking or other-player scores are connected. Use [Run-Slipstream-Arcade.command](../Run-Slipstream-Arcade.command) for a consistent local origin across the game files.

Open **index.html** directly in a browser, or double-click **Run-Lights-Out.command** on macOS. It needs no installation, server or Internet connection.

Five red light groups build up, followed by a random hold. Tap the reaction area or press **Space** when every red light goes out. A run is **five attempts**; false starts count as attempts but are excluded from the median and best valid time. Leaving the tab cancels the active round without counting it.

Results stay in this browser only. No sign-in, analytics, remote requests or leaderboard is included. Storage failures fall back to memory; **Clear saved results** asks before removing local history.

The timer begins in the animation frame that changes the visible cue. A browser cannot verify the physical display/input latency: treat it as a casual same-device game, **not calibrated reaction measurement or professional-driver training**. No user ranking or driver-performance claim is made.

## Integration

The file is self-contained. Link to it normally, or embed `index.html?embed=1` for a compact layout. A `srcDoc` embed can instead inject `<script>window.SLIPSTREAM_EMBED=true;</script>` inside the head, keeping the doctype first. The compact view hides the top navigation/history sidebar while keeping the game and timing explanation. For the proposed sibling landing folder, the standalone back link points to `../../44-interactive-launch/index.html#interactive`.

Flutter can later host the same local file in a WebView or port the state machine into native widgets. Check touch/input timing, pause/resume, safe areas, accessibility and storage behaviour on real target devices before release.

## Verification

Run the deterministic engine checks with Node:

```sh
node tests.cjs
```

Tests cover cue-frame timing, early/duplicate input, five-round statistics, random hold bounds, stale callback cleanup, timeout/clock handling and pause/restart. There are no copied competitor assets, code or sound effects. The approved Slipstream mark is embedded as vector artwork.

Verified: **22 deterministic engine tests passed**. The optional `browser-smoke.cjs` also passed real UI input, false/duplicate starts, blur cancellation, five-attempt completion, local persistence/reset, 375/320 px overflow checks, query embed and flag/srcDoc embed at 390 px, reduced-motion handling, zero page errors and zero remote requests. It uses the developer workspace's Playwright runtime and an installed Chromium browser; the game itself has no such dependency. Clean previews are in `previews/`.

