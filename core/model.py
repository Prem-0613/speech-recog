import whisper
import warnings

# Suppress FP16 warning for CPU if present
warnings.filterwarnings("ignore", message=".*FP16 is not supported on CPU.*")

class WhisperModel:
    _instance = None

    @classmethod
    def get_model(cls):
        if cls._instance is None:
            print("Loading Whisper model...")
            cls._instance = whisper.load_model("base")
            print("Model loaded successfully!")
        return cls._instance
