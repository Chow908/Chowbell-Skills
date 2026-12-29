# Local art pipeline (ComfyUI)
How we make art overnight on one computer, without paying per picture. A Mac or a PC with a good GPU both work.

## The chain
1. **Concept picture** in ComfyUI from a written prompt.
2. **Pick.** A person keeps or passes each one.
3. **3D model** from a kept picture with an image-to-3D model such as Hunyuan3D. Use a front, eye-level picture of one object on a plain background.
4. **Clean up** in Blender: scale, pivot, levels of detail, collision, textures.
5. **Sound** with MMAudio (`game-sound-effects`).

`tools/comfy_batch.py` runs a whole list of prompts through any workflow you export.

## What makes long queues work
- **Resume by file.** A finished picture is skipped, so a restart costs nothing.
- **One heavy job at a time.** Two large models in memory will swap and crawl.
- **Back off on failure** instead of burning through the list, and give up loudly after several in a row.
- **Look for noise.** A job can report success and still save grey or speckled static. Open the pictures.
- **Keep prompts in files** next to the results, so a good one can be found again.
- **A front photo of a person fuses arms to clothing.** Pose them relaxed with a gap, or model the head separately.

## Licences
Check the licence of every model and LoRA before using its output in something you sell. Several popular ones are research or non-commercial only.
