"""
证件照更换底色 — Gradio Web 界面
ID Photo Background Color Changer
"""

from __future__ import annotations

import gradio as gr
from PIL import Image

from utils.photo_utils import (
    PRESET_COLORS,
    SIZE_PRESETS,
    process_photo,
)


def change_background(
    image: Image.Image | None,
    color_preset: str,
    custom_color: str,
    size_preset: str,
    feather: float,
) -> Image.Image | None:
    """
    Process the uploaded photo: remove background + replace with new color.

    Args:
        image: Uploaded PIL Image.
        color_preset: Selected preset color name.
        custom_color: Hex color from color picker (used when preset is "自定义").
        size_preset: Selected size preset name.
        feather: Edge feathering amount.

    Returns:
        Processed PIL Image or None.
    """
    if image is None:
        return None

    # Determine background color
    if color_preset == "自定义":
        bg_color = custom_color
    else:
        bg_color = PRESET_COLORS.get(color_preset, "#FFFFFF")

    # Process the photo
    result = process_photo(
        image=image,
        bg_color_hex=bg_color,
        preset_key=size_preset,
        feather_radius=int(feather),
    )

    return result


# ── Build Gradio UI ──

HEADER = """
# 📸 证件照更换底色

上传一张正面人像照片，一键替换背景色，支持标准证件照尺寸裁剪。
"""

FOOTER = """
---

### 使用说明
1. 上传一张清晰的正面人像照片（JPG/PNG）
2. 选择目标背景色，或使用取色器自定义颜色
3. 选择证件照尺寸（可选）
4. 调整边缘羽化程度使效果更自然
5. 点击"处理照片"，预览满意后右键保存或点击下载按钮

> 💡 **提示**：原照片背景尽量简洁（纯色/白墙最佳），光线均匀，以获得最佳抠图效果。
"""

with gr.Blocks(title="证件照更换底色", theme=gr.themes.Soft()) as demo:
    gr.Markdown(HEADER)

    with gr.Row():
        # ── Left: Input ──
        with gr.Column(scale=1):
            input_image = gr.Image(
                label="上传照片",
                type="pil",
                image_mode="RGB",
                height=350,
            )

            with gr.Group():
                gr.Markdown("### 🎨 背景色选择")
                color_preset = gr.Radio(
                    choices=list(PRESET_COLORS.keys()),
                    value="白色",
                    label="预设颜色",
                )
                custom_color = gr.ColorPicker(
                    label="自定义颜色（需先选择「自定义」）",
                    value="#FFFFFF",
                )

            with gr.Group():
                gr.Markdown("### 📐 尺寸设置")
                size_preset = gr.Radio(
                    choices=list(SIZE_PRESETS.keys()),
                    value="保持原尺寸",
                    label="证件照尺寸",
                )
                feather_slider = gr.Slider(
                    minimum=0,
                    maximum=10,
                    value=2,
                    step=1,
                    label="边缘羽化",
                    info="数值越大边缘越柔和，推荐 1~3",
                )

            process_btn = gr.Button("🔄 处理照片", variant="primary", size="lg")

        # ── Right: Output ──
        with gr.Column(scale=1):
            output_image = gr.Image(
                label="处理结果",
                type="pil",
                image_mode="RGB",
                height=350,
                show_download_button=True,
            )

    gr.Markdown(FOOTER)

    # ── Event bindings ──

    def on_color_preset_change(preset):
        """Enable custom color picker only when '自定义' is selected."""
        return gr.update(interactive=(preset == "自定义"))

    color_preset.change(
        fn=on_color_preset_change,
        inputs=[color_preset],
        outputs=[custom_color],
    )

    # Process button triggers background replacement
    process_btn.click(
        fn=change_background,
        inputs=[
            input_image,
            color_preset,
            custom_color,
            size_preset,
            feather_slider,
        ],
        outputs=[output_image],
    )


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False,
    )
