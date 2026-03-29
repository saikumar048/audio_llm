from fastapi import APIRouter
from app.services.pipeline import run_pipeline

router = APIRouter()

@router.get("/process")
def process():
    
    # ✅ Your local input file (renamed version recommended)
    video_path = "/Users/saikumar_048/Desktop/Hack_LLM/Input1.mp4"
    
    # 🌍 Target language
    lang = "hi"   # change if needed
    
    # 🚀 Run pipeline
    output = run_pipeline(video_path, lang)

    return {
        "message": "Processing completed",
        "output_file": output
    }