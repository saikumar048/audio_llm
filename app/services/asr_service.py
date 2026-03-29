import whisper

# ⚡ best balance for your laptop
model = whisper.load_model("small")

def transcribe(audio_path):
    result = model.transcribe(
        audio_path,
        language=None,  # Auto-detect language
        fp16=False
    )
    text = result.get("text", "")
    segments = result.get("segments", [])
    detected_lang = result.get("language", "unknown")
    return text, segments, detected_lang