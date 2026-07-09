"""
Photo processing utilities for ID photo background replacement.
"""

from __future__ import annotations

import cv2
import numpy as np
from PIL import Image

# ── Standard ID photo size presets (width × height in pixels at 300 DPI) ──

SIZE_PRESETS = {
    "一寸 (25×35mm)": (295, 413),
    "二寸 (35×49mm)": (413, 579),
    "小二寸 (33×48mm)": (390, 567),
    "大一寸 (33×48mm)": (390, 567),
    "五寸 (127×89mm)": (1500, 1050),
    "保持原尺寸": None,
}

# ── Preset background colors for ID photos ──

PRESET_COLORS = {
    "白色": "#FFFFFF",
    "蓝色": "#438EDB",
    "红色": "#D32F2F",
    "浅蓝": "#6BAED6",
    "深红": "#B71C1C",
    "自定义": None,
}


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert hex color string like '#438EDB' to (R, G, B) tuple."""
    if not isinstance(hex_color, str):
        raise ValueError("hex_color must be a string")

    normalized = hex_color.strip().lstrip("#")
    if len(normalized) != 6:
        raise ValueError("hex_color must be in '#RRGGBB' format")

    try:
        return tuple(int(normalized[i : i + 2], 16) for i in (0, 2, 4))
    except ValueError as exc:
        raise ValueError("hex_color must contain only hexadecimal digits") from exc


def apply_edge_feather(
    image: Image.Image, feather_radius: int = 3
) -> Image.Image:
    """
    Smooth the alpha channel edges to avoid harsh cutout borders.

    Args:
        image: RGBA PIL Image.
        feather_radius: Gaussian blur radius for the alpha channel.

    Returns:
        PIL Image with softened alpha channel.
    """
    if image.mode != "RGBA":
        return image

    # Split channels
    r, g, b, a = image.split()

    # Convert alpha to numpy for OpenCV processing
    alpha_np = np.array(a)

    # Apply Gaussian blur to alpha channel
    alpha_blurred = cv2.GaussianBlur(
        alpha_np, (feather_radius * 2 + 1, feather_radius * 2 + 1), 0
    )

    # Merge back
    alpha_pil = Image.fromarray(alpha_blurred)
    result = Image.merge("RGBA", (r, g, b, alpha_pil))
    return result


def replace_background(
    fg_image: Image.Image,
    bg_color_hex: str = "#FFFFFF",
    feather_radius: int = 3,
) -> Image.Image:
    """
    Replace the transparent background of an RGBA image with a solid color.

    Args:
        fg_image: RGBA PIL Image (person with transparent background).
        bg_color_hex: Hex color string for the new background.
        feather_radius: Edge feathering radius (0 to disable).

    Returns:
        PIL Image in RGB mode with the new background color.
    """
    if fg_image.mode != "RGBA":
        fg_image = fg_image.convert("RGBA")

    # Apply edge feathering for natural blending
    if feather_radius > 0:
        fg_image = apply_edge_feather(fg_image, feather_radius)

    # Create solid-color background
    bg_rgb = hex_to_rgb(bg_color_hex)
    background = Image.new("RGBA", fg_image.size, (*bg_rgb, 255))

    # Composite foreground onto background
    result = Image.alpha_composite(background, fg_image)
    return result.convert("RGB")


def resize_to_preset(
    image: Image.Image, preset_size: tuple[int, int] | None
) -> Image.Image:
    """
    Resize and crop an image to fit a target size, maintaining aspect ratio
    with center crop.

    Args:
        image: PIL Image.
        preset_size: Target (width, height) or None to keep original size.

    Returns:
        Resized PIL Image.
    """
    if preset_size is None:
        return image

    target_w, target_h = preset_size
    src_w, src_h = image.size

    # Calculate scale to fill the target dimensions
    scale = max(target_w / src_w, target_h / src_h)
    new_w = int(src_w * scale)
    new_h = int(src_h * scale)

    # Resize with high-quality resampling
    resized = image.resize((new_w, new_h), Image.LANCZOS)

    # Center crop
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    cropped = resized.crop((left, top, left + target_w, top + target_h))

    return cropped


def process_photo(
    image: Image.Image,
    bg_color_hex: str = "#FFFFFF",
    preset_key: str = "保持原尺寸",
    feather_radius: int = 3,
) -> Image.Image:
    """
    End-to-end photo processing pipeline:
    background removal → color replacement → size adjustment.
    """
    from utils.bg_remover import remove_background

    preset_size = SIZE_PRESETS.get(preset_key)

    # Step 1: Remove background
    fg = remove_background(image)

    # Step 2: Replace background with selected color
    result = replace_background(fg, bg_color_hex, feather_radius)

    # Step 3: Resize to preset dimensions
    result = resize_to_preset(result, preset_size)

    return result
