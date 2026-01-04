from fastapi import FastAPI
from pydantic import BaseModel
from core.dialog import dialog_step
from memory.database import init_db
from fastapi import UploadFile, File
from api.self_edit_api import router as self_edit_router
from api.diff_api import router as diff_router

app = FastAPI()

app.include_router(self_edit_router)
app.include_router(diff_router)

@app.on_event("startup")
def startup():
    init_db()

class Message(BaseModel):
    text: str

@app.post("/chat")
def chat(msg: Message):
    return {"reply": dialog_step(msg.text)}

@app.post("/voice")
async def voice(file: UploadFile = File(...)):
    audio_bytes = await file.read()

    from voice.pipeline import voice_step
    reply = voice_step(audio_bytes)

    return {
        "transcribed": True,
        "reply": reply
    }