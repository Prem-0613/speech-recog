<div align="center">
  <h1>🎤 Live Speech & Subtitle System</h1>
  <p><i>A modular, real-time speech-to-text platform powered by OpenAI Whisper, FastAPI, and Gradio.</i></p>
</div>

---

## ⚡ Features

- **Unified Core Engine**: A single, memory-efficient Whisper AI singleton.
- **Interactive Web UI**: Record and transcribe instantly natively in your browser.
- **Developer API**: Robust RESTful endpoint (`/api/transcribe`) for integrations.
- **Live CLI Tool**: Independent background script to stream subtitles safely into the terminal.

## 🛠️ Installation

> **Note:** Ensure you have **FFmpeg** installed on your system to process audio.

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

## 🚀 Quickstart

### 1. Start the Web Server (UI + API)

Launch the FastAPI application:

```bash
uvicorn main:app --reload
```
- **Web Interface:** [http://localhost:8000/](http://localhost:8000/)
- **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

### 2. Start Live Terminal Subtitles

Need rolling subtitles right in your console without the web interface? Run:

```bash
python live_subtitle.py
```
