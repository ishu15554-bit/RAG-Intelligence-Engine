
import json

import whisper

print("Loading Whisper model...")

model = whisper.load_model("large-v2")

print("Whisper model loaded successfully!")

result = model.transcribe(audio="AUDIO/sample.mp3", language="hi", task="translate")
chunks = []
for segment in result["segments"]:
    chunks.append({"start": segment["start"], "end": segment["end"], "text": segment["text"]})

print(chunks)

with open("output.json", "w") as f:
    json.dump(chunks,f)
