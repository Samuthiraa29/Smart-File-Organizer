# Smart File Organizer (Python Automation Tool) 📂

Smart File Organizer is a Python-based automation tool that helps users organize files in a directory by categorizing them into folders such as Images, Documents, Videos, Music, and Others. This project improves file management efficiency and reduces manual effort.

---

## 👨‍💻 My Contribution

- Designed and developed the complete file organization logic using Python
- Implemented file handling using built-in modules like `os` and `shutil`
- Created automated folder categorization based on file extensions
- Ensured smooth handling of files and directories without affecting existing folders
- Built a user-friendly command-line interface for easy interaction

---

## 🚀 Features

- Automatically categorizes files into folders:
  - Images (.jpg, .png, .jpeg, .gif)
  - Documents (.pdf, .txt, .docx)
  - Videos (.mp4, .mkv, .avi)
  - Music (.mp3, .wav)
  - Others (unrecognized file types)
- Creates folders dynamically if they do not exist
- Prevents modification of existing directories
- Fast and efficient file sorting
- Simple and easy-to-use interface

---

## 🛠️ Tech Stack

- **Language**: Python
- **Libraries Used**:
  - `os` (file and directory handling)
  - `shutil` (file moving operations)

---

## ⚙️ How It Works

1. User provides a folder path
2. Program scans all files in the folder
3. Identifies file types using extensions
4. Creates required folders (if not already present)
5. Moves files into corresponding folders

---

## ▶️ How to Run

1. Install Python (if not installed)

2. Clone the repository
```bash
git clone https://github.com/yourusername/smart-file-organizer.git
cd smart-file-organizer
3. Run the script
python main.py
4. Enter the folder path
Enter folder path to organize: C:\Users\YourName\Downloads
5. The program will automatically organize files into categorized folders


##💡 Project Purpose

This project was developed to solve the common problem of unorganized files in directories and to demonstrate automation using Python in real-world scenarios.