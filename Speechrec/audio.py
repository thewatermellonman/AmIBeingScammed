import sounddevice as sd
import queue
import json

from vosk import Model, KaldiRecognizer

SAMPLE_RATE = 16000
CHANNELS = 1
BLOCK_SIZE = 1024

audio_queue = queue.Queue()

model = Model("models/vosk-model-small-en-us-0.15")
rec = KaldiRecognizer(model, SAMPLE_RATE)

def callback(indata, frames, time, status):

    audio_queue.put(bytes(indata))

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

            if rec.AcceptWaveform(audio_data):
                result = json.loads(rec.Result())
                print("FINAL:", result["text"])
            else:
                result = json.loads(rec.PartialResult())
                print("PARTIAL:", result["partial"])

except KeyboardInterrupt:
    print("\nstopped recording")