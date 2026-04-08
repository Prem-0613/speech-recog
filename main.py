from fastapi import FastAPI
import gradio as gr

from api.routes import router
from ui.gradio_app import create_gradio_interface

app = FastAPI(title="Speech Recognition API", description="FastAPI app with Gradio UI")

# Include the API router
app.include_router(router, prefix="/api")

# Create and mount the Gradio Interface
gradio_interface = create_gradio_interface()
app = gr.mount_gradio_app(app, gradio_interface, path="/")
