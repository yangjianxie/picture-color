"""
Background removal utility using rembg (U2-Net based).
"""

import io
import os
import tempfile
from pathlib import Path

from PIL import Image

# pymatting/numba may fail to initialize caching in some app-managed Python
# environments unless it has an explicit writable cache directory.
_numba_cache_dir = Path(tempfile.gettempdir()) / "picture-color-numba-cache"
_numba_cache_dir.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("NUMBA_CACHE_DIR", str(_numba_cache_dir))

from rembg import remove


def remove_background(image: Image.Image) -> Image.Image:
    """
    Remove the background from a portrait photo.

    Args:
        image: PIL Image in any mode.

    Returns:
        PIL Image in RGBA mode with transparent background.
    """
    # Convert to RGB bytes for rembg
    if image.mode == "RGBA":
        # Composite onto white first to avoid edge artifacts
        bg = Image.new("RGBA", image.size, (255, 255, 255, 255))
        image = Image.alpha_composite(bg, image)
    elif image.mode != "RGB":
        image = image.convert("RGB")

    # Convert PIL Image to bytes
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    input_bytes = buf.getvalue()

    # Remove background
    output_bytes = remove(input_bytes)

    # Load back as PIL Image with alpha channel
    result = Image.open(io.BytesIO(output_bytes)).convert("RGBA")
    return result
