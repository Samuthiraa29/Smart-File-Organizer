import os
import shutil

# Folder path (change this to your folder)
folder_path = input("Enter folder path to organize: ")

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Music": [".mp3", ".wav"],
    "Others": []
}

# Create folders if not exist
for folder in file_types:
    path = os.path.join(folder_path, folder)
    if not os.path.exists(path):
        os.makedirs(path)

# Move files
for file in os.listdir(folder_path):
    file_path = os.path.join(folder_path, file)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get extension
    _, ext = os.path.splitext(file)

    moved = False

    for folder, extensions in file_types.items():
        if ext.lower() in extensions:
            shutil.move(file_path, os.path.join(folder_path, folder, file))
            moved = True
            break

    # If not matched → Others
    if not moved:
        shutil.move(file_path, os.path.join(folder_path, "Others", file))

print("✅ Files organized successfully!")