import os
import requests

# ملفات صوتية جاهزة (أصوات بشرية حقيقية - WAV)
urls = [
    "https://www2.cs.uic.edu/~i101/SoundFiles/StarWars3.wav",
    "https://www2.cs.uic.edu/~i101/SoundFiles/preamble.wav",
    "https://www2.cs.uic.edu/~i101/SoundFiles/ImperialMarch60.wav",
    "https://www2.cs.uic.edu/~i101/SoundFiles/taunt.wav",
    "https://www2.cs.uic.edu/~i101/SoundFiles/gettysburg.wav",
]

# المكان اللي هيتحفظ فيه الصوت
out_dir = "data/real"
os.makedirs(out_dir, exist_ok=True)

for i, url in enumerate(urls):
    print(f"Downloading file {i+1}/{len(urls)} ...")
    filename = os.path.join(out_dir, f"real_{i+1}.wav")
    r = requests.get(url)
    with open(filename, "wb") as f:
        f.write(r.content)

print("✅ Finished downloading real audio files.")
