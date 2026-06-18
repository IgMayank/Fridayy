from recorder import record_until_silence
from whisper import transcribe
from llm import ask_llm
from llm_voice import speak
import random

welcome_messages = [
    "Welcome boss. How can I assist you today?",
    "Good to see you boss. What can I do for you?",
    "Friday at your service boss.",
    "Ready when you are boss.",
    "Hello boss. How may I help you today?"
]

welcome_message = random.choice(welcome_messages)

speak(welcome_message)


while True:

    record_until_silence()

    user_text = transcribe("audio/input.wav")

    print("\nYou:", user_text)

    response = ask_llm(user_text)

    print("\nFriday:", response)

    speak(response)

