from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from logic.transcription import getText
from logic.llm import getChatResponse
from logic.speech import getSpeech
import tempfile
import os

router = APIRouter()

async def player(audioPath):
    if not os.path.exists(audioPath):
        return {"error": "Audio file not found"}
    
    return FileResponse(
        path=audioPath, 
        media_type="audio/mpeg"
    )


@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    contents = await file.read()   
    path = ""
    # 1. Create file but prevent auto-deletion on close
    try:
        temp_file = tempfile.NamedTemporaryFile(delete=False)
        temp_file.write(contents)
        temp_file.close() 
        path += temp_file.name
        transcript = getText(path)
        ai_response = getChatResponse(transcript)
        resAudioPath = await getSpeech(ai_response)
        return await player(resAudioPath)
    finally:
        os.unlink(temp_file.name)
