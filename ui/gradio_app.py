import gradio as gr
from services.transcription import transcribe_audio_file

# Gradio UI formulation
try:
    # Gradio 4.x
    audio_input = gr.Audio(sources=["microphone"], type="filepath")
except TypeError:
    # Fallback for Gradio 3.x
    audio_input = gr.Audio(source="microphone", type="filepath")

def create_gradio_interface():
    interface = gr.Interface(
        fn=transcribe_audio_file,
        inputs=audio_input,
        outputs="text",
        title="🎤 Live Subtitle Generator",
        description="Speak into your microphone and get subtitles instantly. (Requires FFmpeg installed on your system)"
    )
    return interface
