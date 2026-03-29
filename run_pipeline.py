from app.services.pipeline import run_pipeline
from app.services.audio_service import extract_audio
from app.services.asr_service import transcribe
from app.services.translation_service import translate_text
from app.services.tts_service import generate_speech
from app.services.sync_service import merge_audio_video

import time
import os

video_path = "/Users/saikumar_048/Desktop/Hack_LLM/input.mp4"
lang = "te"  # Force translation to Telugu
output_video = False  # Set True to also produce dubbed video

if not os.path.exists(video_path):
    print(f"❌ Input video file not found: {video_path}")
    exit(1)

print(f"🚀 Auto-Detected Language ➜ {lang.upper()} Dubbing Started...")
result = run_pipeline(video_path, lang, output_video=output_video)
if result.get("error"):
    print(f"❌ Pipeline failed: {result['error']}")
    exit(1)

print("✅ Done!")
print("🔊 Dubbed Audio:", result.get("dubbed_audio"))
if result.get("dubbed_video"):
    print("🎬 Dubbed Video:", result.get("dubbed_video"))
else:
    print("🎬 Dubbed video not generated (output_video=False)")