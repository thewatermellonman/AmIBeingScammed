import sounddevice as sd
import numpy as np
import queue

SAMPLE_RATE = 44100
CHANNELS = 1
BLOCK_SIZE = 1024

audio_queue = queue.Queue()

printed_info = False

def callback(indata, frames, time, status):
    global printed_info

    audio_queue.put(bytes(indata))

    audio = np.frombuffer(indata, dtype=np.int16)

    rms = np.sqrt(np.mean(audio.astype(np.float32)**2))
    print(f"RMS: {rms:2f}")

try:
    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        blocksize=BLOCK_SIZE,
        dtype='int16',
        callback=callback
    ):
        print("recording, ctrl+c to stop")

        while True:
            audio_data = audio_queue.get()

            print(len(audio_data))

        while True:
            sd.sleep(10000)
except KeyboardInterrupt:
    print("\nstopped recording")