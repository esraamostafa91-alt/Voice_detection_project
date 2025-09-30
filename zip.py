import shutil

# اسم الفولدر اللي فيه المشروع
project_folder = "voice_detection_project"

# إنشاء ZIP
shutil.make_archive("voice_detection_project", 'zip', project_folder)

print("✅ ZIP created successfully! Look for voice_detection_project.zip in the same folder.")
