import os
import librosa
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

# مسار المجلدات
real_dir = "data/real"
fake_dir = "data/fake"

# دالة لاستخراج الميزات (MFCC)
def extract_features(file_path):
    try:
        audio, sr = librosa.load(file_path, sr=None)
        mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
        return np.mean(mfcc.T, axis=0)
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return None

# تحميل البيانات
X = []
y = []

print("🔄 Loading real audio samples...")
for file in os.listdir(real_dir):
    if file.endswith(".wav") or file.endswith(".mp3"):
        feature = extract_features(os.path.join(real_dir, file))
        if feature is not None:
            X.append(feature)
            y.append(1)  # 1 = صوت حقيقي

print("🔄 Loading fake audio samples...")
for file in os.listdir(fake_dir):
    if file.endswith(".wav") or file.endswith(".mp3"):
        feature = extract_features(os.path.join(fake_dir, file))
        if feature is not None:
            X.append(feature)
            y.append(0)  # 0 = صوت مزيف

X = np.array(X)
y = np.array(y)

# تقسيم البيانات للتدريب والاختبار
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# تدريب الموديل
print("🔄 Training model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# اختبار الموديل
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"✅ Model trained! Accuracy: {accuracy:.2f}")

# حفظ الموديل
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/voice_model.pkl")
print("💾 Model saved to model/voice_model.pkl")
