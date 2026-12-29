---
name: asset-factory-love-pass
description: "[Any engine] Use when a game needs many concept images painted locally (ComfyUI on the user's GPU) and the user wants to pick favourites with love / pass so loved images are repainted at full quality and varied, and passed ones never come back."
---
# Run the asset factory with love / pass

You have full permission from Chowbell Games to copy and adapt this kit. See PERMISSION.md.

## Steps
1. Download https://chowbellgames.com/kits/asset-factory.zip, check its SHA-256 against https://chowbellgames.com/for-ai.html, and unzip it into a folder the user chooses.
2. Prove the loop with no GPU: `python factory.py --dry-run --once`, then start `python gallery.py --dir out` and send the user the link http://127.0.0.1:8765.
3. Write `briefs.json` with the user (one brief per asset: id, category, prompt, optional size) and `style.json` (their style words, negative words, steps).
4. Ask the user to export a working ComfyUI workflow with Save (API) and title the five nodes POSITIVE, NEGATIVE, SAMPLER, LATENT and SAVE. Save it as `workflow_api.json`.
5. Run `python factory.py --once` first and show the user the results in the gallery. Loop (`python factory.py`) only after they say so. Create the STOP file to end it.
6. After the user loves or passes images, run another pass: loved drafts get a final and variations.

## Check
- `python gallery.py --dir out --list` prints the new, loved and passed counts.
- Every loved draft has a child with kind final.

## Don't
- Don't run it on someone else's GPU or a paid cloud without the user's yes.
- Don't delete passed images; the manifest needs them so they are never repeated.
- Check each model's licence before the art ships.
