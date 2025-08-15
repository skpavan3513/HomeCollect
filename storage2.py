import os
import shutil
import time
import random

folder_name = "Collected_Files"

file_types = {
    "text": [".txt", ".doc", ".docx", ".pdf"],
    "audio": [".mp3", ".wav", ".aac", ".flac"],
    "video": [".mp4", ".avi", ".mkv", ".mov"],
    "images": [".jpg", ".jpeg", ".png", ".gif"]
}

# Ask for target username
target_user = input("Enter the target username: ").strip()

# Path to that user's home directory
user_home = f"/home/{target_user}"

if not os.path.exists(user_home):
    print(f"[!] User '{target_user}' not found.")
    exit()

# Save collected files in script's directory
script_path = os.path.dirname(os.path.abspath(__file__))
target_folder = os.path.join(script_path, folder_name)

if not os.path.exists(target_folder):
    os.makedirs(target_folder)

print(">>> Initializing Data Extraction Protocol...")
time.sleep(1)
print(f">>> Scanning files from /home/{target_user} ...")
time.sleep(1)

for root, dirs, files in os.walk(user_home):
    for file in files:
        file_path = os.path.join(root, file)
        if target_folder in file_path:
            continue
        ext = os.path.splitext(file)[1].lower()
        if any(ext in exts for exts in file_types.values()):
            try:
                shutil.copy2(file_path, target_folder)
                print(f"[ACCESS GRANTED] Extracting: {file_path}")
                time.sleep(random.uniform(0.1, 0.3))
            except Exception as e:
                print(f"[ERROR] Could not copy {file_path} :: {e}")

print(">>> Data Extraction Complete.")
print(">>> Stored in:", target_folder)
