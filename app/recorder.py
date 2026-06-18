import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
from collections import deque

RATE = 16000
THRESHOLD = 0.027
SILENCE_DURATION = 2
CHUNK_DURATION = 0.1    

def record_until_silence(filename="audio/input.wav"):
    print("wating for Speech")

    recorded_audio=[]
    recording = False
    silent_time = 0

    with sd.InputStream(
        samplerate=RATE,
        channels=1,
        dtype="float32"
    ) as stream:
        
        PREBUFFER_SECONDS = 1
        prebuffer = deque(
            maxlen=int(PREBUFFER_SECONDS /CHUNK_DURATION)
        )
        
        while True:
            chunk , _ = stream.read(
                int(RATE * CHUNK_DURATION)
            )
            prebuffer.append(chunk.copy())

            volume = np.sqrt(np.mean(chunk*2))

            print(f"volume :{volume:.6f}")

            if volume > THRESHOLD:

                if not recording:
                    print("Listening...")
                    recording=True
                    recorded_audio.extend(list(prebuffer))

                silent_time = 0
                recorded_audio.append(chunk.copy())

            elif recording:
                recorded_audio.append(chunk.copy())

                silent_time += CHUNK_DURATION

                if silent_time >= SILENCE_DURATION:
                    break
        audio = np.concatenate(recorded_audio)

        write(filename ,RATE,(audio*32767).astype(np.int16))
        print("Alright..")