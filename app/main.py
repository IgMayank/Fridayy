from recorder import record_until_silence
from whisper import transcribe
from llm import ask_llm
from llm_voice import speak


while True:

    record_until_silence()

    user_text = transcribe("audio/input.wav")

    print("\nYou:", user_text)

    response = ask_llm(user_text)

    print("\nFriday:", response)

    speak(response)

