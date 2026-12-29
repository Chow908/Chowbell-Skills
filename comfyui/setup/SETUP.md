# Set up ComfyUI from the studio's export

This bundle has the studio's ComfyUI workflows, the list of custom nodes with exact versions, settings, and a list of the models they use. It does not contain the models themselves. Get those from their original sources (the Models table on the website links to a search for each file), and check each model's license before you use it commercially. Several (Qwen Image, Hunyuan3D, Stable Audio, MiniMax, TRELLIS) are non-commercial or community licensed.

Exported December 15, 2026 from ComfyUI commit d7ccaa84794dd08136aaa27cb9ca005f64444fa9 (Apple Silicon, macOS, Python 3.14).

## What is in the bundle

```
workflows/ui/            saved workflows: drag a .json onto the ComfyUI canvas to open it
workflows/api/           API-format graphs for scripts (POST to /prompt); they do not open as canvases
workflows/node-examples/ the example workflows that ship with each custom node
custom_nodes/custom_nodes.txt   each custom node: folder | git remote | exact commit
custom_nodes/local/      two small local nodes (tos_nano_banana, websocket_image_save.py)
settings/                comfy.settings.json and the workflow list for the Pixaroma pack
environment/             ComfyUI commit, Python version and hardware (system.txt) and the pip packages (requirements-freeze.txt)
models-manifest.txt      every model file, its folder and size
```

## 1. ComfyUI

```
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
git checkout d7ccaa84794dd08136aaa27cb9ca005f64444fa9    # the exported version, or stay on the latest
python3 -m venv venv
venv/bin/pip install -r requirements.txt                  # Windows: venv\Scripts\pip
```

On Windows with an NVIDIA card, install the CUDA build of PyTorch first (see the ComfyUI README).

## 2. Models

Download each file in `models-manifest.txt` into the folder named in its path, under ComfyUI's `models` folder (for example `diffusion_models/qwen/qwen_image_2.1_int8_convrot.safetensors`). If your models live elsewhere, point ComfyUI at them with `extra_model_paths.yaml` in the ComfyUI folder:

```yaml
models:
    base_path: /path/to/your/models/
    checkpoints: checkpoints/
    diffusion_models: |
        diffusion_models/
        unet/
    loras: loras/
    vae: vae/
    text_encoders: |
        text_encoders/
        clip/
    clip_vision: clip_vision/
    controlnet: controlnet/
    ipadapter: ipadapter/
    embeddings: embeddings/
    clip_projections: clip_projections/
    mmaudio: mmaudio/
```

## 3. Custom nodes

For each line in `custom_nodes/custom_nodes.txt`:

```
cd ComfyUI/custom_nodes
git clone <remote> <folder>
git -C <folder> checkout <commit>
<ComfyUI venv python> -m pip install -r <folder>/requirements.txt    # where the file exists
```

Then copy everything in `custom_nodes/local/` into `ComfyUI/custom_nodes/`.

- `ComfyUI-AppleSilicon-FP8` and `ComfyUI-TrellisMac` are for Apple Silicon. On Windows with NVIDIA, skip them and use the standard TRELLIS node.
- `tos_nano_banana` reads a Gemini key from the `GEMINI_API_KEY` environment variable. No key is included.
- Faster route: open a workflow, then use ComfyUI-Manager, then Install Missing Custom Nodes.

## 4. Settings and workflows

- Copy `settings/comfy.settings.json` and `settings/pixaroma_workflows_meta.json` to `ComfyUI/user/default/`.
- Copy `workflows/ui/*` to `ComfyUI/user/default/workflows/`. They appear under Workflows in the menu.
- API graphs: `POST http://<host>:8188/prompt` with `{"prompt": <file contents>}`, then wait on `/history/<id>`.

## 5. Start and check

```
python main.py --listen 0.0.0.0 --port 8188
```

Open `http://<host>:8188`, open `workflows/ui/1. Text to Image`, and check that no red missing-node or missing-model box shows. Compare ComfyUI's model lists with `models-manifest.txt`.

## Hunyuan3D meshes

The ComfyUI node `ComfyUI-Hunyuan3d-2-1` with `diffusion_models/hunyuan3d-dit-v2-1-fp16.ckpt` makes meshes inside ComfyUI. Its example workflows are in `workflows/node-examples/ComfyUI-Hunyuan3d-2-1/`.

## Memory

On a 24 GB machine, run one heavy job at a time. A ComfyUI batch and a large language model together can stall it.
