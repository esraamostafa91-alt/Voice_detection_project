@echo off
pip install -r requirements.txt
python train_model.py --real_dir data/real --fake_dir data/fake --out_model models\audio_detector.pkl
pause
