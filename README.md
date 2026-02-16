# 🤖 Gnanagamya — AI-Powered Interactive Robot Assistant

An enterprise-grade, plugin-based Python framework for real-time **object detection**, **conversational AI**, and **speech interaction**. Gnanagamya detects people and objects via a webcam, engages in natural language conversation using DialoGPT, and speaks responses aloud.

---

## ✨ Features

| Feature | Description |
|---|---|
| **Real-Time Object Detection** | YOLOv5 identifies people and objects through a live webcam feed |
| **Conversational AI** | Microsoft DialoGPT generates context-aware, natural responses |
| **Voice Interaction** | Speech recognition captures user questions; TTS speaks replies |
| **Plugin Architecture** | Every capability is an isolated, hot-swappable plugin |
| **YAML Configuration** | All settings in one file — no code changes needed |
| **Environment Variable Secrets** | API keys and tokens stay out of source control |

---

## 🏗️ Architecture

```
Gnanagamya/
├── Core/
│   ├── PluginBase.py            # Abstract lifecycle: Initialize → Execute → Shutdown
│   ├── PluginRegistry.py        # Discover, register, and retrieve plugins
│   └── PipelineOrchestrator.py  # Config → init plugins → run → graceful shutdown
├── Config/
│   └── ConfigManager.py         # YAML loader with ${ENV_VAR} resolution
└── Plugins/
    ├── SpeechPlugin.py          # pyttsx3 TTS + SpeechRecognition
    ├── DetectionPlugin.py       # Ultralytics YOLO object detection
    ├── ConversationPlugin.py    # Hugging Face DialoGPT
    └── InteractionPlugin.py     # Main loop orchestrating all plugins
```

### Plugin Lifecycle

```mermaid
flowchart LR
    A[PipelineOrchestrator] --> B[Load config.yaml]
    B --> C[Register Plugins]
    C --> D[Initialize Plugins]
    D --> E[Execute Entry Plugin]
    E --> F[Shutdown All Plugins]
```

---

## 🚀 Getting Started

### Prerequisites

- **Python** 3.9 or higher
- **CUDA-enabled GPU** (recommended for DialoGPT and YOLO inference)
- **Webcam** and **Microphone**

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/Gnanagamya.git
cd Gnanagamya

# Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux

# Install dependencies
pip install -r requirements.txt
```

### Configuration

1. Copy the environment template and fill in your secrets:

   ```bash
   cp .env.example .env
   ```

2. Edit `config.yaml` to adjust model paths, device, or disable plugins:

   ```yaml
   ConversationPlugin:
     ModelName: "Microsoft/DialoGPT-medium"
     Device: "cuda"    # or "cpu"

   DetectionPlugin:
     ModelPath: "yolov5su.pt"
   ```

> **⚠️ Important:** Never commit your `.env` file or any API keys. The `.gitignore` is configured to exclude all sensitive files.

### Run

```bash
python Main.py
```

Or with a custom config:

```bash
python Main.py --config path/to/custom_config.yaml
```

**Controls:**
- Say **"stop"** to end the conversation
- Press **Q** to quit the video window

---

## 🔌 Creating a Custom Plugin

1. Create a new file in `Gnanagamya/Plugins/`:

   ```python
   from Gnanagamya.Core.PluginBase import PluginBase

   class MyCustomPlugin(PluginBase):
       Name = "MyCustomPlugin"
       Version = "1.0.0"

       def Initialize(self, Config):
           # Load models, open connections, etc.
           pass

       def Execute(self, Context):
           # Your logic here
           return Context

       def Shutdown(self):
           # Cleanup resources
           pass
   ```

2. Register it in `Main.py`:

   ```python
   from Gnanagamya.Plugins.MyCustomPlugin import MyCustomPlugin

   Orchestrator.RegisterPlugins([
       SpeechPlugin,
       DetectionPlugin,
       ConversationPlugin,
       MyCustomPlugin,        # ← Add here
       InteractionPlugin,
   ])
   ```

3. Add its config section to `config.yaml`:

   ```yaml
   MyCustomPlugin:
     Enabled: true
     SomeSetting: "value"
   ```

---

## 📁 Project Structure

```
Gnana/
├── .env.example              # Environment variable template (safe to commit)
├── .gitignore                # Excludes secrets, weights, caches
├── config.yaml               # Application configuration
├── Main.py                   # Entry point
├── requirements.txt          # Python dependencies
├── setup.py                  # Package metadata
├── code.py                   # Original monolithic script (preserved)
├── README.md                 # This file
└── Gnanagamya/               # Main package
    ├── __init__.py
    ├── __main__.py
    ├── Core/                 # Framework internals
    ├── Config/               # Configuration management
    └── Plugins/              # Built-in and custom plugins
```

---

## 🔒 Security

- **No API keys or secrets are stored in source code or config files.**
- Sensitive values use `${ENV_VAR}` placeholders in `config.yaml`, resolved at runtime from environment variables.
- `.gitignore` explicitly excludes `.env`, `*.key`, `*.pem`, `*.secret`, `*.token`, and `api_keys.*` files.
- Model weight files (`*.pt`, `*.onnx`) are also excluded from version control.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [OpenCV](https://opencv.org/) | Webcam capture and frame display |
| [Ultralytics YOLO](https://github.com/ultralytics/ultralytics) | Real-time object detection |
| [Hugging Face Transformers](https://huggingface.co/) | DialoGPT conversational model |
| [pyttsx3](https://pypi.org/project/pyttsx3/) | Offline text-to-speech |
| [SpeechRecognition](https://pypi.org/project/SpeechRecognition/) | Google Speech-to-Text |
| [PyYAML](https://pyyaml.org/) | Configuration parsing |

---

## 📜 License

This project is provided as-is for educational and research purposes.

---

<p align="center">
  <b>Gnanagamya</b> — See. Listen. Respond. 🤖
</p>
