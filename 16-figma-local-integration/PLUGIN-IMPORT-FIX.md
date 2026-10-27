# Plugin loading error — confirmed cause

20 October 2026

The supplied Figma console log reports ENOENT for /Users/anonymax/Documents/dist/code.js. Figma is resolving the manifest's relative main path from Documents. That location lacks the companion dist folder.

The installed ProPlay plugin files match the v0.6.0 release archive. The manifest itself is correct; importing or copying it alone into a different folder breaks its relative paths.

## Import the complete package

1. Download figwright-plugin-v0.6.0.zip and extract the entire ZIP into one folder.
2. Confirm that folder contains manifest.json and a dist subfolder containing code.js and index.html.
3. In Figma Desktop, open Plugins → Development → Manage plugins in development. Remove the broken Figwright registration if present (this does not delete design layers).
4. Choose Import plugin from manifest and select manifest.json INSIDE that extracted folder.
5. Run Figwright in the Slipstream file while Codex is open.

Alternatively, import the already verified manifest at:

/Volumes/WORK/ABX-2 (CODE AND PROJECTS)/Codex Projects-02/CLIENT WORK/ProPlay/16-figma-local-integration/plugin/manifest.json

In the file picker, Command-Shift-G opens Go to Folder, where that complete path can be pasted. This avoids downloading the manifest as a standalone file.

Do not move only manifest.json afterward. Move the complete folder if relocating the plugin.

The current server ping succeeds but reports zero connected plugins. Successful end-to-end connection remains pending import and run. No manifest modification or server reinstall is needed for the ENOENT error shown.
