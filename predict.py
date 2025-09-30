import sys
import librosa
import os
import librosa
import numpy as np
import os
import librosa
import numpy as np
import joblib
import sounddevice as sd
from scipy.io.wavfile import write

# تحميل الموديل
model = joblib.load("model/voice_model.pkl")


# دالة لاستخراج الميزات
def extract_features(file_path):
    audio, sr = librosa.load(file_path, sr=None)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    return np.mean(mfcc.T, axis=0)


# اختيار العملية
print("Choose an option:")
print("1 - Predict on all files in data/real & data/fake")
print("2 - Record your voice and predict")
choice = input("Enter 1 or 2: ").strip()

if choice == "1":
    folders = ["data/real", "data/fake"]
    for folder in folders:
        print(f"\n📂 Checking folder: {folder}")
        for file in os.listdir(folder):
            if file.lower().endswith((".mp3", ".wav")):
                path = os.path.join(folder, file)
                try:
                    features = extract_features(path).reshape(1, -1)
                    pred = model.predict(features)[0]
                    label = "REAL ✅" if pred == 1 else "FAKE ❌"
                    print(f"{file}: {label}")
                except Exception as e:
                    print(f"Error with {file}: {e}")

elif choice == "2":
    duration = int(input("⏱ Enter duration of recording in seconds: "))
    fs = 44100  # sample rate
    print("🎤 Recording...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()

    output_file = "my_recording.wav"
    write(output_file, fs, recording)
    print(f"💾 Recording saved as {output_file}")

    features = extract_features(output_file).reshape(1, -1)
    pred = model.predict(features)[0]
    label = "REAL ✅" if pred == 1 else "FAKE ❌"
    print(f"Your recorded voice: {label}")

else:
    print("❌ Invalid choice! Please enter 1 or 2.")
