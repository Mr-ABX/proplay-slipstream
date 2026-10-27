# Private ProPlay / Slipstream backup

This repository is the private backup of this local ProPlay workspace. It contains research, private working notes, design exports, source assets, scripts, the landing-page prototype, store-media concepts and the Lights Out game. Keep it private; review private commercial/founder notes before adding collaborators or sharing a client handoff.

Snapshot prepared 27 October 2026. Existing deliverables are preserved. Reinstallable node_modules, caches, OS files, runtime logs, the scratch download-test HTML and credential filenames are excluded by .gitignore. A targeted credential-pattern scan found no matches in the inspected project text files; this is not a guarantee that every sensitive value can be detected. No Git LFS or paid storage setup was enabled.

The backup covers files under this directory, not the user's entire computer or the live Figma document. Existing PNG/PDF/JSON exports are included. Export the current Figma file as a .fig file periodically if an independently restorable editable canvas backup is needed; no new .fig export is included in this snapshot.

## Future updates

From this ProPlay directory, review changes first:

```sh
git status --short
git diff
```

Then commit the intended files and push. For a deliberate complete workspace update after reviewing newly added files:

```sh
git add .
git diff --cached --stat
git commit -m "Update Slipstream project backup"
git push
```

Saving a local file alone does not update GitHub. Changes need to be committed and pushed. This setup does not schedule automatic uploads.

GitHub works well for versioned source, documents and modest project assets. Keep an additional independent backup for important client work and large media archives. If large binary files begin changing often, consider a separate media archive or Git LFS after reviewing its storage/bandwidth terms. Do not upload passwords, API keys or unnecessary client personal data.

GitHub's documented regular-Git file limit and large-file guidance: https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github . Repository limits: https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits .

A private backup is not a public open-source licence. Existing third-party asset/source licence and rights notes remain applicable.
