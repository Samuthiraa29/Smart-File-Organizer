# Smart File Organizer

A full-stack web application for organizing files into categories and downloading them as a ZIP.

## Features

- User authentication (signup/login)
- Multiple file upload
- Automatic file categorization (Images, Documents, Videos, Music, Others)
- ZIP download of organized files
- Clean, modern UI

## Prerequisites

- Python 3.8+
- MongoDB installed and running locally
- pip for package management

## Installation

1. Clone or download the project files.

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Ensure MongoDB is running on localhost:27017.

4. Update `.env` file with your MongoDB URI and a secure secret key:
   ```
   MONGO_URI=mongodb://localhost:27017/smart_file_organizer
   SECRET_KEY=your_super_secret_key_here
   ```

## Running the Application

1. Start the Flask app:
   ```
   python app.py
   ```

2. Open your browser and go to `http://localhost:5000`

3. Sign up for a new account or login with existing credentials.

4. On the dashboard, select a folder containing your files to upload.

5. Click "Organize Files" to process and download the organized ZIP.

## Project Structure

```
Smart-File-Organizer/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── templates/
│   ├── index.html         # Dashboard
│   ├── login.html         # Login page
│   └── signup.html        # Signup page
├── temp_uploads/          # Temporary upload directory (auto-created)
└── README.md             # This file
```

## How It Works

1. **Authentication**: Users sign up/login with secure password hashing stored in MongoDB.

2. **File Upload**: Multiple files are uploaded to a temporary directory.

3. **Organization**: Files are categorized based on extensions and moved to appropriate folders.

4. **ZIP Creation**: All organized files are compressed into a ZIP file.

5. **Download**: The ZIP file is automatically sent to the user for download.

6. **Cleanup**: Temporary files are cleared after each upload.

## Security Features

- Secure password hashing with Werkzeug
- Filename sanitization
- Session-based authentication
- Duplicate filename handling

## Categories

- **Images**: .jpg, .jpeg, .png, .gif, .bmp, .webp
- **Documents**: .pdf, .docx, .doc, .txt, .xlsx, .pptx
- **Videos**: .mp4, .mkv, .avi, .mov
- **Music**: .mp3, .wav, .flac, .m4a
- **Others**: All other file types