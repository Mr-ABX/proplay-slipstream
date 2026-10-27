# ProPlay — local Figma integration
20 October 2026 · Figwright 0.6.0

## Installed status
- @figwright/mcp 0.6.0 installed under this folder, version pinned in package.json and package-lock.json.
- Matching plugin release extracted to plugin/manifest.json and plugin/dist/.
- Registered as an enabled stdio MCP server named figwright in Codex's global settings, using absolute Node and server paths. Existing official Figma connector retained.
- Installation lifecycle scripts disabled.
- No Figma canvas was modified during installation or testing.
- Live plugin/document connection is NOT verified. It requires user import/run in Figma Desktop and a Codex reload.

## Finish connection
1. In Figma Desktop, open the Slipstream file.
2. Choose Plugins → Development → Import plugin from manifest…
3. Select this file:
/Volumes/WORK/ABX-2 (CODE AND PROJECTS)/Codex Projects-02/CLIENT WORK/ProPlay/16-figma-local-integration/plugin/manifest.json
4. Reload/restart Codex so it loads the newly registered MCP server. Keep Figma open.
5. Run Plugins → Development → Figwright in the Slipstream file. Leave the plugin running.
6. Ask Codex to verify Figwright ping and list_files. It must report a connected plugin and the correct Slipstream file before reading or changing artwork.
If it reports no plugin, this is not a completed connection. Do not claim success from server-only ping.
The plugin may initially say Waiting until Codex has started the server.
No Figma personal token, account cookies or replacement login is required by this plugin workflow.

## Tests actually completed
tests/smoke-test-results.json records:
- MCP initialize succeeded with protocol 2025-03-26 and server 0.6.0.
- Tool discovery returned 117 tools; frame/text/component creation and screenshot tools are present.
- Server-only ping succeeded and explicitly reported zero connected plugins.
- HTTP relay health returned 200.
- An untrusted Host header was refused with HTTP 403.
- An untrusted Origin header was refused with HTTP 403.
The test server was stopped afterward; Codex starts its configured server when loaded.
npm audit (production dependency tree) returned zero known vulnerabilities at installation time. This is not a complete security audit.
Plugin SHA-256 matched GitHub release metadata:
9a519b74907d39df7f1fe70a3c0833bf03acdfe09082b591c840d08b0aea70a2

## What it supports and what it does not promise
This is a separate local Figma Plugin API workflow. It does not reset, extend or spoof the official remote MCP quota.
It exposes tools to author editable frames, text, vectors, components, layouts and other file content while the user-run plugin is open in an authorized file. The installed release's actual tools/list is saved in the test report; do not claim all capabilities described on main are present in 0.6.0.
Figma file permissions, editor/plugin restrictions, computer resources and Codex usage limits still apply. “Unlimited power” and zero suspension risk cannot be guaranteed.
The selected package has no Figma approval certification established in this review. Figma's public Plugin API supports normal read/write plugins; use only authorized files and ordinary plugin actions.
Do not disable Host/Origin checks or set FIGWRIGHT_ALLOW_ANY_ORIGIN=1. The original plugin manifest allows all network domains to support URL image imports; this broad permission is a remaining review consideration. Keep assets local where possible.
The relay is local, but design data used in a Codex conversation is still sent to the AI service under the user's normal settings. Do not interpret upstream “local-only” wording as offline AI.
Only use production write tools after confirming the intended file. First end-to-end test should be read-only metadata/screenshot, followed by a clearly named small editable test frame and cleanup if appropriate.

## Rollback
Remove the Figwright development plugin from Figma.
Remove the MCP entry with: codex mcp remove figwright
Keep this folder until you no longer need its installed server and plugin. No project documents or designs need deletion.

## Sources
- Figwright setup and capability claims: https://github.com/awdr74100/figwright
- Pinned release: https://github.com/awdr74100/figwright/releases/tag/v0.6.0
- Security model: https://github.com/awdr74100/figwright/blob/v0.6.0/SECURITY.md
- Official Plugin API: https://developers.figma.com/docs/plugins/
- Official MCP limits: https://developers.figma.com/docs/figma-mcp-server/rate-limits-access/
- Developer terms: https://www.figma.com/legal/developer-terms/

