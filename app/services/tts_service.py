from gtts import gTTS

def generate_speech(text, lang, run_id):
    output = f"data/output/tts_{run_id}.mp3"

    tts = gTTS(text=text, lang=lang, slow=False)
    tts.save(output)

    return output