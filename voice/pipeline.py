from voice.stt import transcribe_audio
from voice.tts import speak
from core.dialog import dialog_step

def voice_step(audio_bytes: bytes) -> str:
    text = transcribe_audio(audio_bytes)
    response = dialog_step(text)
    speak(response)
    return response
