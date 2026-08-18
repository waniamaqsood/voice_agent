import edge_tts
import tempfile

voice = "en-US-AriaNeural"

async def getSpeech(response):
    communicate = edge_tts.Communicate(response, voice)
    path = ""
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.close() 
    path += temp_file.name
    await communicate.save(path)
    return path