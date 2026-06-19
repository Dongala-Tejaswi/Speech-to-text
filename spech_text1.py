import os
import sounddevice as sd
import soundfile as sf
from groq import Groq
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
duration = 10  
sample_rate = 16000
print("Recording started... Speak now!")
audio = sd.rec(
    int(duration * sample_rate),
    samplerate=sample_rate,
    channels=1,
    dtype='float32'
)
sd.wait()
print("Recording finished!")
audio_file = "recorded_audio.wav"
sf.write(audio_file, audio, sample_rate)

# Send to Groq
with open(audio_file, "rb") as file:
    transcription = client.audio.transcriptions.create(
        file=file,
        model="whisper-large-v3"
    )

print("\n===== TRANSCRIPTION =====\n")
print(transcription.text)