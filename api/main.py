from fastapi import FastAPI, Request
from memory.database import init_db

from api.self_edit_api import router as self_edit_router
from api.diff_api import router as diff_router
from api.time_api import router as time_router
from api.confidence_api import router as confidence_router
from api.goals_api import router as goals_router
from api.ethics_api import router as ethics_router

from core.dialog import dialog_step_with_memory


app = FastAPI()

# ─────────────────────────────────────────────
# Routers
# ─────────────────────────────────────────────
app.include_router(self_edit_router)
app.include_router(diff_router)
app.include_router(time_router)
app.include_router(confidence_router)
app.include_router(goals_router)
app.include_router(ethics_router)


# ─────────────────────────────────────────────
# Startup
# ─────────────────────────────────────────────
@app.on_event("startup")
def startup():
    init_db()


# ─────────────────────────────────────────────
# CHAT — абсолютная устойчивость
# ─────────────────────────────────────────────
@app.post("/chat")
async def chat(request: Request):
    """
    C1-G SAFE CHAT
    Принимает ЛЮБОЙ payload.
    НИКОГДА не падает.
    """

    try:
        payload = await request.json()
    except Exception:
        payload = None

    # --- Нормализация входа ---
    if isinstance(payload, dict):
        text = payload.get("text", "")
        format_mode = payload.get("format_mode")
    elif isinstance(payload, str):
        text = payload
        format_mode = None
    else:
        text = ""
        format_mode = None

    try:
        reply = dialog_step_with_memory(
            text=text,
            format_mode=format_mode
        )
    except Exception:
        # 🔒 Последний защитный контур
        reply = (
            'Входной текст:\n'
            '""\n\n'
            'Ограничение:\n'
            'Ответ ограничен предоставленным входным текстом.'
        )

    return {"reply": reply}


# ─────────────────────────────────────────────
# VOICE
# ─────────────────────────────────────────────
@app.post("/voice")
async def voice(file):
    audio_bytes = await file.read()

    from voice.pipeline import voice_step
    reply = voice_step(audio_bytes)

    return {
        "transcribed": True,
        "reply": reply
    }
