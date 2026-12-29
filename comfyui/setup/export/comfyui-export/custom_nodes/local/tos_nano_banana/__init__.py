"""Nano Banana for asset drafts. Edits one reference photo. DreamShaper does not."""
import base64
import io
import json
import os
import urllib.error
import urllib.request

import numpy as np
import torch
from PIL import Image

KEY_FILE = os.path.expanduser("~/tos-site/.gemini-key")
MODEL = "gemini-2.5-flash-image"


def gemini_key():
    key = (os.environ.get("GEMINI_API_KEY") or "").strip()
    if key:
        return key
    if os.path.isfile(KEY_FILE):
        return open(KEY_FILE).read().strip()
    return ""


class NanoBananaEdit:
    """Edit one photo into one asset still. The reference image is the object."""

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {
            "image": ("IMAGE",),
            "prompt": ("STRING", {"multiline": True, "default": ""}),
        }}

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "edit"
    CATEGORY = "image/gemini"

    def edit(self, image, prompt):
        key = gemini_key()
        if not key:
            raise RuntimeError("Nano Banana needs the AI Studio key in ~/tos-site/.gemini-key")
        frame = image[0].detach().cpu().numpy()
        frame = (np.clip(frame, 0, 1) * 255).astype(np.uint8)
        buf = io.BytesIO()
        Image.fromarray(frame).save(buf, format="PNG")
        body = {
            "contents": [{"role": "user", "parts": [
                {"text": prompt},
                {"inlineData": {"mimeType": "image/png", "data": base64.b64encode(buf.getvalue()).decode()}},
            ]}],
            "generationConfig": {"responseModalities": ["TEXT", "IMAGE"]},
        }
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s"
            % (MODEL, key)
        )
        req = urllib.request.Request(
            url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.loads(resp.read().decode())
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:400]
            raise RuntimeError("Nano Banana HTTP %s %s" % (exc.code, detail))
        raw = ""
        for part in (((data.get("candidates") or [{}])[0].get("content") or {}).get("parts") or []):
            inline = part.get("inlineData") or part.get("inline_data") or {}
            if inline.get("data"):
                raw = inline["data"]
                break
        if not raw:
            note = ""
            for part in (((data.get("candidates") or [{}])[0].get("content") or {}).get("parts") or []):
                if part.get("text"):
                    note = part["text"][:200]
            raise RuntimeError("Nano Banana returned no image. %s" % note)
        out = Image.open(io.BytesIO(base64.b64decode(raw))).convert("RGB")
        arr = np.asarray(out).astype(np.float32) / 255.0
        return (torch.from_numpy(arr)[None, ...],)


NODE_CLASS_MAPPINGS = {"NanoBananaEdit": NanoBananaEdit}
NODE_DISPLAY_NAME_MAPPINGS = {"NanoBananaEdit": "Nano Banana"}
