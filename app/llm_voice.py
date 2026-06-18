import subprocess
from pathlib import Path

VOICE_MODEL = "voices/en_US-amy-medium.onnx"

def speak(text):

    output_file = "response.wav"

    subprocess.run(
        [
            "piper",
            "--model",
            VOICE_MODEL,
            "--output_file",
            output_file
        ],
        input=text,
        text=True,
        capture_output=True
    )

    subprocess.run(
        [
            "powershell",
            "-c",
            f"(New-Object Media.SoundPlayer '{output_file}').PlaySync();"
        ]
    )

