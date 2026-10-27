# Component inventory and web direction
Checked **27 October 2026**. Discovery only; no packages or other projects were modified.

## What is actually installed

No React Bits/21st source installation or `components` sourcing skill was found in **ProPlay** or the checked `~/.codex/skills`, `~/.agents/skills` and `~/.claude/skills` folders. This is a bounded search, not proof that it exists nowhere. ProPlay’s only package manifest contains Figwright, not a frontend stack.

Existing reusable **tool dependencies** were resolved read-only:
- React **19.3.0**, React DOM **19.3.0**, esbuild **0.25.12**, Framer Motion **12.43.0**, Vite **6.4.4**: `/Volumes/WORK/ABX-2 (CODE AND PROJECTS)/Codex Projects-02/Sync Projects & Chats/Cuey-Codex/landing/node_modules/`.
- esbuild is also available at `/Volumes/WORK/ABX-2 (CODE AND PROJECTS)/Codex Projects-02/- Codex - Projects and Chats/Motion Design Toolkit/node_modules/esbuild/lib/main.js`.
- Node runtime: `/Users/anonymax/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node`.

Do not copy another client/project’s application code or change its packages. The bundled document runtime does **not** resolve React/esbuild at its top-level package root.

## Suitable visual references and licences

[React Bits Tilted Card](https://reactbits.dev/components/tilted-card) demonstrates cursor tilt, glare and depth; [Aurora](https://reactbits.dev/backgrounds/aurora) demonstrates a calm moving background. Both are references for restrained phone depth and red ambient light, not reasons to add a heavy effects catalogue.

React Bits installs **component source**, not one universal runtime package. Check each component’s dependencies. Its current [licence](https://github.com/DavidHDev/react-bits/blob/main/LICENSE.md) is **MIT + Commons Clause**: commercial end-product use is allowed, notices must travel with substantial copied source, and component resale/redistribution is restricted. It is not unconditionally plain MIT. [Installation](https://reactbits.dev/get-started/installation).

21st requires checking the individual component’s licence; its [terms](https://docs.21st.dev/terms) separately restrict demo/media reuse and automated collection. Do not copy marketplace preview imagery or bypass paid access. Merely viewing a demo does not license the screenshot.

## Recommended implementation

Build original React components for pointer tilt, a subtle gradient/grain layer, screenshot tabs, FAQ and reveal-on-scroll. Keep native scrolling, keyboard operation and `prefers-reduced-motion`; disable tilt on coarse pointers. No WebGL is required for the requested app-focused page.

For the requested **single HTML file**, compile JSX locally with esbuild using the verified dependency folder as `nodePaths`, bundle React/React DOM to an **IIFE**, and inline the bundle, CSS and selected image/font data URIs. Retain applicable MIT notices inside the deliverable. No runtime CDN is needed. This is a build recommendation, not an already completed landing implementation. [esbuild API](https://esbuild.github.io/api/#node-paths), [legal comments](https://esbuild.github.io/api/#legal-comments).

