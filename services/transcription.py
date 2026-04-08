from core.model import WhisperModel

def transcribe_audio_file(audio_path: str) -> str:
    """Transcribes an audio file path into a string."""
    if audio_path is None:
        return "No audio detected"

    model = WhisperModel.get_model()
    try:
        result = model.transcribe(audio_path, fp16=False)
        return result["text"]
    except FileNotFoundError:
        return "Error: FFmpeg is likely missing. Please install FFmpeg to process audio files."

def transcribe_audio_array(audio_array) -> str:
    """Transcribes an audio numpy array directly."""
    model = WhisperModel.get_model()
    result = model.transcribe(audio_array, fp16=False)
    return result.get("text", "").strip()
