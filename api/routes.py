from fastapi import APIRouter, UploadFile, File
import shutil
import os
from services.transcription import transcribe_audio_file

router = APIRouter()

@router.post("/transcribe/")
async def transcribe_api(file: UploadFile = File(...)):
    """
    API endpoint to transcribe uploaded audio files.
    """
    # Save the file temporarily
    temp_file_path = f"temp_{file.filename}"
    with open(temp_file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # Process the file using the same transcription service
        text = transcribe_audio_file(temp_file_path)
    finally:
        # Cleanup
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)

    return {"filename": file.filename, "transcription": text}

@router.get("/health")
def health_check():
    return {"status": "ok"}
