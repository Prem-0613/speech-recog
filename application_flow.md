# 🌊 Application Data Flow

This document outlines the architectural flow of the newly modularized Speech Recognition application. 

> [!TIP]
> The beauty of this modular architecture is **reusability**. The core model and transcription logic are decoupled from any specific interface, allowing the API, the Gradio UI, and the CLI to share the exact same logic.

## 🏗️ High-Level Architecture Diagram

```mermaid
graph TD
    %% User Interfaces
    User["User"] -->|"Browser"| UI["Gradio UI (:8000/ )"]
    Dev["Developer"] -->|"HTTP POST"| API["FastAPI Endpoint (:8000/api/)"]
    CLI_User["Terminal User"] -->|"Commands"| CLI["live_subtitle.py (CLI)"]

    %% Application Layer
    UI -->|"Audio File"| Main["main.py"]
    API -->|"Audio File"| Main
    Main -->|"File Path"| Srv["services/transcription.py"]
    CLI -->|"Numpy Array"| Srv

    %% Core Logic
    Srv -->|"Request Model"| Core["core/model.py (Singleton)"]
    Core -->|"Load/Return Model"| Srv
    Srv -->|"Transcribe"| Whisper(("Whisper AI"))
    Whisper -->|"Text Output"| Srv
```

## 📍 Step-by-Step Execution Flows

### 1. 🚀 Initialization (`uvicorn main:app`)
- **Entrypoint:** `main.py` is invoked.
- **FastAPI Setup:** Instantiates the base API shell.
- **API Routes:** Mounts native FastAPI routes from `api/routes.py` under the `/api` prefix.
- **Gradio Mount:** Mounts the Gradio application created in `ui/gradio_app.py` onto the home root (`/`).
- **Wait State:** Enters a listening state without preemptively loading the heavy Whisper model into RAM.

### 2. 🎤 Gradio UI Interaction
- The user navigates to `http://localhost:8000/`.
- Audio is recorded, and Gradio abstracts it into a temporary system filepath.
- This path is sent to `services/transcription.py` `-> transcribe_audio_file()`.
- The service asks `core/model.py` for the AI model instance.
- **Lazy Loading**: `core` initializes the Whisper model into memory (if it hasn't been already), and returns the instance.
- Audio is converted to text and pushed back to the frontend dashboard.

### 3. 🌐 API Endpoint Usage
- A client or other application fires an HTTP POST requesting transcription at `/api/transcribe/`.
- `api/routes.py` intercepts this, caching the incoming stream to a temporary file on disk.
- It routes perfectly into `services/transcription.py`, reusing the same active memory pipeline as Gradio.
- The service processes it, returns the text, and `api/routes.py` packages it into a standardized JSON response while dynamically cleaning up the temporary file.

### 4. 💻 Live CLI Usage (`live_subtitle.py`)
- You invoke an independent process via `python live_subtitle.py`.
- Generates rolling 5-second `numpy` arrays via `sounddevice`.
- Reaches directly into `services/transcription.py` `-> transcribe_audio_array()`.
- Bypasses file-saving complexity entirely, executing directly on the buffer and printing terminal output in real-time.
