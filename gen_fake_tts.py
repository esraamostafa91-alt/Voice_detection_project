import os
from gtts import gTTS

# فولدر حفظ الملفات المزيفة
OUT_DIR = "data/fake"
os.makedirs(OUT_DIR, exist_ok=True)

# الجمل اللي هيتم تحويلها لصوت
texts = [
    "Hello, this is an AI generated voice sample.",
    "This is another fake audio sample for testing.",
    "We are testing fake versus real voices.",
    "Detecting deepfake audio is important.",
    "This is a generated voice sample for the project."
]

# عدد الملفات اللي عايزة تولديها
n = int(input("How many fake audio samples to generate? (مثلاً 10): ") or "10")
lang = input("TTS language code (en or ar) [en]: ").strip() or "en"

for i in range(n):
    text = texts[i % len(texts)]
    tts = gTTS(text=text, lang=lang)
    out_path = os.path.join(OUT_DIR, f"fake_{i+1}.mp3")
    tts.save(out_path)
    print("Generated:", out_path)

print(f"✅ Finished generating {n} fake audio samples in {OUT_DIR}")
