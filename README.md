# 📸 证件照更换底色

一键更换证件照背景色，支持多种标准尺寸裁剪。基于 [rembg](https://github.com/danielgatis/rembg) (U2-Net) 深度学习人像分割模型，无需手动抠图，效果自然。

## ✨ 功能特性

- **智能抠图** — 基于 U2-Net 深度学习模型，自动分离人像与背景
- **预设背景色** — 白色、蓝色、红色等常见证件照底色，一键切换
- **自定义颜色** — 支持取色器自由选择任意背景色
- **标准尺寸** — 内置 1 寸、2 寸、小 2 寸等标准证件照尺寸预设
- **边缘羽化** — 可调节羽化程度，避免生硬的贴图边缘
- **在线预览** — Web 界面，实时预览处理效果

## 🚀 快速开始

### 环境要求

- Python 3.9+
- pip

### 安装

```bash
# 克隆项目
git clone https://github.com/yangjianxie/picture-color.git
cd picture-color

# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

> 首次运行时会自动下载 U2-Net 模型文件（约 170MB），请保持网络畅通。

### 运行

```bash
python app.py
```

浏览器会自动打开 `http://127.0.0.1:7860`，上传照片即可开始使用。

## 📖 使用说明

1. **上传照片** — 点击左侧上传框，选择一张正面人像照片（JPG/PNG）
2. **选择背景色** — 在预设颜色中选择，或切换到「自定义」后使用取色器
3. **选择尺寸**（可选）— 选择标准证件照尺寸进行裁剪，默认保持原尺寸
4. **调整羽化** — 拖动滑块控制边缘柔和程度，推荐 1~3
5. **处理照片** — 点击「处理照片」按钮，等待几秒钟
6. **下载结果** — 右侧预览满意后，点击图片上的下载按钮保存

> 💡 **提示**：原照片背景尽量简洁（纯色墙面最佳），光线均匀，可获得最佳抠图效果。

## 🛠️ 技术栈

| 组件 | 技术 | 说明 |
|------|------|------|
| 背景移除 | [rembg](https://github.com/danielgatis/rembg) | 基于 U2-Net 的人像分割模型 |
| 图像处理 | Pillow + OpenCV | 颜色替换、边缘羽化、尺寸裁剪 |
| Web 界面 | [Gradio](https://gradio.app) | 交互式机器学习演示界面 |
| 模型推理 | ONNX Runtime | 高效模型推理引擎 |

## 📁 项目结构

```
picture-color/
├── app.py                 # Gradio Web 主入口
├── requirements.txt       # Python 依赖
├── README.md              # 项目说明
├── .gitignore             # Git 忽略规则
└── utils/
    ├── __init__.py
    ├── bg_remover.py      # 背景移除（rembg 封装）
    └── photo_utils.py     # 图像处理工具函数
```

## 📝 License

MIT License
