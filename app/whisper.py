from faster_whisper import WhisperModel

model = WhisperModel(
    "small",
    device="cuda",
    compute_type="float16"

)
def transcribe(audio_path):
    segments , _ = model.transcribe(audio_path,beam_size=5)

    text = ""

    for segment in segments:
        text += segment.text

    return text.strip()