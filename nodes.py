"""ComfyUI custom nodes for Flux 4 via BeatAPI (flux-3.1-image)."""
from __future__ import annotations

import io
import urllib.request
from typing import Any, Dict, Tuple

from .beatapi_client import (
    DEFAULT_MODEL,
    extract_media_url,
    resolve_model,
    submit_and_poll,
    tensor_to_png_bytes,
    upload_png_bytes,
)

MODELS = ["flux-3.1-image"]
RESOLUTIONS = ["1K","2K","4K"]
ASPECT_RATIOS = ["21:9","2:1","16:9","3:2","7:5","4:3","5:4","1:1","4:5","3:4","5:7","2:3","9:16","1:2"]


def _url_to_comfy_image(url: str) -> Any:
    import numpy as np
    from PIL import Image

    with urllib.request.urlopen(url, timeout=60) as resp:
        raw = resp.read()
    img = Image.open(io.BytesIO(raw)).convert("RGB")
    arr = np.asarray(img, dtype=np.float32) / 255.0
    try:
        import torch
        return torch.from_numpy(arr)[None, ...]
    except ImportError:
        return arr[None, ...]


class BeatAPIFlux4ImageNode:
    """Generate or edit 1K–4K images with Flux 4 on BeatAPI (flux-3.1-image)."""

    CATEGORY = "BeatAPI/Flux 4"
    RETURN_TYPES = ("IMAGE", "STRING", "STRING")
    RETURN_NAMES = ("image", "image_url", "task_id")
    FUNCTION = "generate"

    @classmethod
    def INPUT_TYPES(cls) -> Dict[str, Any]:
        return {
            "required": {
                "prompt": ("STRING", {"multiline": True, "default": ""}),
                "model": (MODELS, {"default": DEFAULT_MODEL}),
                "resolution": (RESOLUTIONS, {"default": "1K"}),
                "aspect_ratio": (ASPECT_RATIOS, {"default": "1:1"}),
                "output_format": (["jpeg","png"], {"default": "jpeg"}),
                "quality": (["quality","fast"], {"default": "quality"}),
            },
            "optional": {
                "api_key": ("STRING", {"default": "", "multiline": False}),
                "custom_model_override": ("STRING", {"default": ""}),
                
                "reference_image_1": ("IMAGE",),
                "reference_image_2": ("IMAGE",),
                "poll_timeout": ("INT", {"default": 180, "min": 20, "max": 600}),
            },
        }

    def generate(
        self,
        prompt: str,
        model: str,
        resolution: str,
        aspect_ratio: str,
        output_format: str = "jpeg",
        quality: str = "quality",
        api_key: str = "",
        custom_model_override: str = "",
        background: str = "AUTO",
        task: str = "none",
        reference_image_1: Any = None,
        reference_image_2: Any = None,
        poll_timeout: int = 180,
    ) -> Tuple[Any, str, str]:
        payload: Dict[str, Any] = {
            "model": resolve_model(custom_model_override or model),
            "prompt": prompt,
        }
        payload["output_format"] = output_format
        payload["quality"] = quality
        if True:
            payload["resolution"] = resolution
            payload["aspect_ratio"] = aspect_ratio
        
        ref_urls = []
        for img in (reference_image_1, reference_image_2):
            if img is not None:
                ref_urls.append(upload_png_bytes(tensor_to_png_bytes(img), api_key))
        if ref_urls:
            payload["images"] = ref_urls

        task = submit_and_poll(payload, api_key=api_key, poll_timeout=poll_timeout)
        image_url = extract_media_url(task)
        return (_url_to_comfy_image(image_url), image_url, str(task["id"]))


NODE_CLASS_MAPPINGS = {
    "BeatAPIFlux4ImageNode": BeatAPIFlux4ImageNode,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "BeatAPIFlux4ImageNode": "BeatAPI Flux 4 Image (flux-3.1-image)",
}
