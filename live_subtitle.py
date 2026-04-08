import sounddevice as sd
import numpy as np
from services.transcription import transcribe_audio_array

def record_audio(duration=5, fs=16000):
    print("🎤 Listening...")
    # Whisper expects 16kHz, single channel, float32 array
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='float32')
    sd.wait()
    return audio.flatten()

if __name__ == "__main__":
    print("Press Ctrl+C to stop.")
    try:
        while True:
            audio = record_audio()
        
            print("⏳ Processing...")
            text = transcribe_audio_array(audio)
        
            if text:
                print("💬 Subtitle:", text)
            else:
                print("💬 [No speech detected]")
            print("-" * 50)
    except KeyboardInterrupt:
        print("\nStopping live subtitle generation.")
