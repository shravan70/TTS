import sounddevice as sd
import soundfile as sf
from TTS.api import TTS

# -----------------------------
# Step 1: Record sample voice
# -----------------------------
duration = 10  # seconds
sample_rate = 16000
sample_voice_file = "sample_voice.wav"

print(f"Recording your voice for {duration} seconds... Speak now!")
audio_data = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1)
sd.wait()
sf.write(sample_voice_file, audio_data, sample_rate)
print(f"Sample voice saved as {sample_voice_file}")

# -----------------------------
# Step 2: Load TTS model
# -----------------------------
tts = TTS(model_name="tts_models/multilingual/multi-dataset/your_tts")  # CPU-friendly

# -----------------------------
# Step 3: Generate cloned voice
# -----------------------------
output_file = "cloned_output.wav"
text_to_speak = "Hello! This is a cloned voice demo, using your own voice.The dataset contains a total of 31,613 paragraphs that are separated by new lines. The content of each paragraph is not specified, but it can be assumed that the paragraphs cover a wide range of topics and subjects.The use of this dataset may be helpful for natural language processing tasks such as text classification, summarization, or language modeling. Additionally, the dataset could be used for training machine learning algorithms that require large amounts of textual data. However, it is worth noting that the dataset may contain biases or inaccuracies, as the information on Wikipedia is not always verified or peer-reviewed."

tts.tts_to_file(
    text=text_to_speak,
    speaker_wav=sample_voice_file,
    file_path=output_file,
    language="en"  # <-- Important for multi-lingual model
)

print(f"Cloned voice saved to {output_file}")
