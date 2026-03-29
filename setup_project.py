import os

# 📁 Folder structure
folders = [
    "app",
    "app/routes",
    "app/services",
    "app/utils",
    "data/input",
    "data/output"
]

# 📄 Files and content
files = {
    "requirements.txt": """fastapi
uvicorn
openai-whisper
torch
pydub
moviepy
googletrans==4.0.0-rc1
gtts
ffmpeg-python
pyannote.audio
""",

    "app/config.py": """MODE = "local"
DEFAULT_LANG = "hi"
""",

    "app/main.py": """from fastapi import FastAPI
from app.routes.process import router

app = FastAPI()
app.include_router(router)

@app.get("/")
def home():
    return {"message": "Audio Dubbing Platform Running"}
""",

    "app/routes/process.py": """from fastapi import APIRouter, UploadFile, File, Form
from app.services.pipeline import run_pipeline
import os

router = APIRouter()

@router.post("/process")
async def process(file: UploadFile = File(...), lang: str = Form(...)):
    os.makedirs("data/input", exist_ok=True)

    file_path = f"data/input/{file.filename}"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    output = run_pipeline(file_path, lang)

    return {"output_file": output}
""",

    "app/services/pipeline.py": """from app.services.audio_service import extract_audio, clean_audio
from app.services.asr_service import transcribe
from app.services.translation_service import translate_text
from app.services.tts_service import generate_speech
from app.services.sync_service import merge_audio_video
from app.services.diarization_service import diarize

def run_pipeline(video_path, lang):
    audio = extract_audio(video)
    clean = clean_audio(audio)

    speakers = diarize(clean)

    text, segments = transcribe(clean)
    translated = translate_text(text, lang)

    speech = generate_speech(translated, lang)

    final_video = merge_audio_video(video_path, speech)

    return final_video
""",

    "app/services/audio_service.py": """import subprocess
from pydub import AudioSegment

def extract_audio(video):
    output = "data/output/audio.wav"
    subprocess.run(["ffmpeg", "-i", video, "-ar", "16000", "-ac", "1", output])
    return output

def clean_audio(audio):
    sound = AudioSegment.from_file(audio)
    sound = sound.normalize()
    output = "data/output/clean.wav"
    sound.export(output, format="wav")
    return output
""",

    "app/services/asr_service.py": """import whisper

model = whisper.load_model("base")

def transcribe(audio):
    result = model.transcribe(audio)
    return result["text"], result["segments"]
""",

    "app/services/translation_service.py": """from app.config import MODE
from googletrans import Translator

translator = Translator()

def translate_text(text, lang):
    return translator.translate(text, dest=lang).text
""",

    "app/services/tts_service.py": """from gtts import gTTS

def generate_speech(text, lang):
    output = "data/output/tts.mp3"
    tts = gTTS(text=text, lang=lang)
    tts.save(output)
    return output
""",

    "app/services/sync_service.py": """import subprocess

def merge_audio_video(video, audio):
    output = "data/output/final.mp4"
    subprocess.run([
        "ffmpeg", "-i", video, "-i", audio,
        "-c:v", "copy", "-map", "0:v:0",
        "-map", "1:a:0", output
    ])
    return output
""",

    "app/services/diarization_service.py": """from pyannote.audio import Pipeline

pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")

def diarize(audio):
    diarization = pipeline(audio)
    speakers = []

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        speakers.append({
            "speaker": speaker,
            "start": turn.start,
            "end": turn.end
        })

    return speakers
"""
}

# 📁 Create folders
for folder in folders:
    os.makedirs(folder, exist_ok=True)

# 📄 Create files
for file_path, content in files.items():
    with open(file_path, "w") as f:
        f.write(content)

print("✅ Project structure created successfully!")