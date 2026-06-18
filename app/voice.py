import pyttsx3

engine = pyttsx3.init()

for i, voice in enumerate(engine.getProperty("voices")):
    print(i, voice.name)
    print(voice.id)
    print("-" * 50)