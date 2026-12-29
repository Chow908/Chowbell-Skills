# Asset factory with love / pass (Chowbell Games)

Paint concept art for a list of briefs on your own GPU with ComfyUI, overnight. In the morning, open the gallery and press Love or Pass on each image. The next pass repaints every loved image at full quality and makes variations of it. Passed images are never repeated. This is the loop that painted the Dark Gloom concept art (402 loved, 152 passed so far).

## Use it in 4 steps
1. Try it with no GPU: `python factory.py --dry-run --once`, then `python gallery.py --dir out` and open http://127.0.0.1:8765.
2. Copy `briefs.example.json` to `briefs.json` and `style.example.json` to `style.json`. Write your briefs and your art style.
3. In ComfyUI, build a workflow that works, title five nodes POSITIVE, NEGATIVE, SAMPLER, LATENT and SAVE, and export it with Save (API) as `workflow_api.json`. `workflow_api.example.json` shows a plain checkpoint workflow, and `workflow_api.qwen-image-2.1.json` is the Qwen Image 2.1 graph we use ourselves (download the model files from the links on https://chowbellgames.com/credits.html and check their licences).
4. Run `python factory.py` (it loops; create a file called STOP to end it), review in the gallery, and let it repaint what you loved.

Files land in `out/<category>/<brief>/`. Every image is in `out/manifest.json` with its prompt, seed and verdict.

Python 3.8 or newer, standard library only. It talks only to the ComfyUI address you give it (default http://127.0.0.1:8188) and pays for nothing.

Free to copy, change, rebrand and ship. See PERMISSION.md and LICENSE (MIT No Attribution). Model weights keep their own licences.
