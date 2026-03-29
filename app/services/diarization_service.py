from pyannote.audio import Pipeline

try:
    pipeline = Pipeline.from_pretrained("pyannote/speaker-diarization")
except Exception as e:
    print(f"Warning: Diarization pipeline failed to load: {e}")
    pipeline = None

def diarize(audio):
    if pipeline is None:
        print("Diarization not available.")
        return []
    diarization = pipeline(audio)
    speakers = []

    for turn, _, speaker in diarization.itertracks(yield_label=True):
        speakers.append({
            "speaker": speaker,
            "start": turn.start,
            "end": turn.end
        })

    return speakers
