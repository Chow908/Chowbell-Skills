---
name: love-pass-review
description: "Love Swipes. Review twelve sample images. Swipe right to love, left to pass. Press U to undo. Decisions stay in manifest.json."
---
Check the download from https://chowbellgames.com/kits/lovepass-gallery.zip against its SHA-256 on https://chowbellgames.com/for-ai.html. Extract into a new folder. Ask before publishing, writing a manifest to an existing folder or changing the network address.

# Love Swipes

Choose favorite concepts from an image folder. Your decisions stay in a local manifest. Passing an image never deletes it. Python 3.8 or newer is enough.

## Try twelve sample images

Extract into a fresh folder. Open a terminal inside lovepass-gallery and run `python gallery.py --demo`. Use py on Windows or python3 on macOS and Linux if needed. Visit http://127.0.0.1:8765 on the same device. Stop with Ctrl+C. The sample manifest stays in demo-images/.

## Review your own folder

Run `python gallery.py --dir "my images"` with your folder path. The gallery scans subfolders for JPG, JPEG, PNG and WebP. Use a writable folder and back up any existing manifest.json. If that filename belongs to another tool, add `--manifest "review.json"` and reuse that option on later runs. Use one reviewer at a time. If the port is busy, add `--port 8766` and open that port instead.

| Action | Touch or mouse | Keyboard |
| --- | --- | --- |
| Keep for another round | Swipe the image right or select Love | L |
| Set aside | Swipe left or select Pass | P |
| Reverse the last decision | Undo | U |
| Move focus | Select a card | Arrow keys |

Use New for the remaining queue. Open Loved, Passed or All to revisit a choice. Selecting the same verdict button again clears it. Undo history lasts until reload. Saved choices survive a restart. Wait for the Saved message before closing.

## Hand off the picks

Run `python gallery.py --dir "my images" --list` for counts. Each entry in manifest.json has a path and status of new, loved or passed. Keep file paths stable between rounds. Use loved paths as references and exclude passed items from your next brief. The gallery records decisions only. It does not generate images or upload your files.

Keep the default loopback address. See LICENSE and PERMISSION.md for reuse terms.
