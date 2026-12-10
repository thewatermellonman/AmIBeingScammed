import sounddevice as sd
import numpy as np

SAMPLE_RATE = 44100
CHANNELS = 1
BLOCK_SIZE = 1024

printed_info = False

def callback(indata, frames, time, status):
    global printed_info

    if status:
        print(status)
    
    if not printed_info:
        print("Shape:", indata.shape)
        print("Dtype:", indata.dtype)
        printed_info = True

    rms = np.sqrt(np.mean(indata**2))
    bar_length = int(rms * 1000)

    print("█" * bar_length)


try:
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        blocksize=BLOCK_SIZE,
        callback=callback
    ):
        print("recording, ctrl+c to stop")

        while True:
            sd.sleep(10000)
except KeyboardInterrupt:
    print("\nstopped recording")