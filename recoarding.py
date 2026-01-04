import sounddevice as sd
import soundfile as sf

def record_chunk(filename, duration=30, sr=16000):
    print(f"🎤 Recording {duration} seconds… Speak now!")
    audio = sd.rec(int(duration * sr), samplerate=sr, channels=1)
    sd.wait()
    sf.write(filename, audio, sr)
    print(f"✅ Saved {filename}")

# Record 10 chunks of 30 sec = 5 minutes
for i in range(1, 11):
    record_chunk(f"myvoice_{i:02d}.wav", duration=20)
