import subprocess

def merge_audio_video(video_path, audio_path, run_id):
    output = f"data/output/dubbed_{run_id}.mp4"

    subprocess.run([
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-i", audio_path,
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-af", "volume=2.5",  # Amplify dubbed audio to match original volume
        "-shortest",
        output
    ], check=True)

    return output