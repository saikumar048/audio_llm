import subprocess

def extract_audio(video_path, run_id):
    output = f"data/output/audio_{run_id}.wav"

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",

        # 🔥 improves speech clarity
        "-af", "highpass=f=200, lowpass=f=3000, volume=2.5",

        output
    ], check=True)

    return output