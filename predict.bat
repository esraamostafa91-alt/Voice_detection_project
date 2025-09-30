@echo off
python predict.py --model models\audio_detector.pkl --audio_file %1
pause
