from app.services.pipeline import run_pipeline

# ✅ Your input file path
video_path = "/Users/saikumar_048/Desktop/Hack_LLM/Input1.mp4"

# 🌍 Target language
lang = "hi"

print("🚀 Starting Audio Dubbing...")

output = run_pipeline(video_path, lang)

print("✅ Done!")
print("Output saved at:", output)