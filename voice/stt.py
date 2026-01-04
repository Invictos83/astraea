import whisper
import tempfile
import soundfile as sf

model = whisper.load_model("base")  # можно small / medium

def transcribe_audio(audio_bytes: bytes) -> str:
    with tempfile.NamedTemporaryFile(suffix=".wav") as f:
        f.write(audio_bytes)
        f.flush()
        result = model.transcribe(f.name, language="ru")
        return result["text"]
