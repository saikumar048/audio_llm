from app.services.audio_service import extract_audio
from app.services.asr_service import transcribe
from app.services.translation_service import translate_text
from app.services.tts_service import generate_speech
from app.services.sync_service import merge_audio_video
import time

def run_pipeline(video_path, lang=None, output_video=True):

    run_id = str(int(time.time()))  # 🔥 unique file ID

    try:
        # 1. Extract audio
        audio = extract_audio(video_path, run_id)

        # 2. Speech → Text with source language detection
        text, segments, detected_lang = transcribe(audio)
        print("📝 Transcribed Text:", text)
        print("🧠 Detected source language:", detected_lang)

        if not isinstance(text, str):
            text = " ".join(text)

        if not text.strip():
            return {
                "error": "No speech detected.",
                "dubbed_audio": None,
                "dubbed_video": None
            }

        # 3. Decide target language
        if lang is None:
            if detected_lang and detected_lang.startswith("en"):
                target_lang = "te"
            else:
                target_lang = "en"
        else:
            target_lang = lang

        print(f"🎯 Translating to: {target_lang}")

        # 4. Translate
        translated = translate_text(text, target_lang)
        print(f"🌍 {target_lang.upper()} Text:", translated)

        # 5. Generate speech
        speech = generate_speech(translated, target_lang, run_id)

        if output_video:
            final = merge_audio_video(video_path, speech, run_id)
            return {
                "dubbed_audio": speech,
                "dubbed_video": final,
                "error": None
            }

        return {
            "dubbed_audio": speech,
            "dubbed_video": None,
            "error": None
        }

    except Exception as e:
        return {
            "error": f"Pipeline failure: {e}",
            "dubbed_audio": None,
            "dubbed_video": None
        }