import os
import shutil
import zipfile
import tempfile
from flask import Flask, render_template, request, redirect, url_for, session, flash, send_file
from pymongo import MongoClient
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev_key")

# MongoDB Setup
client = MongoClient(os.getenv("MONGO_URI"))
db = client['smart_file_organizer']
users_collection = db['users']

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".flac", ".m4a"],
    "Others": []
}

# Temporary upload folder
UPLOAD_FOLDER = 'temp_uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if users_collection.find_one({'username': username}):
            flash('Username already exists!', 'error')
            return redirect(url_for('signup'))
        
        hashed_password = generate_password_hash(password)
        users_collection.insert_one({'username': username, 'password': hashed_password})
        flash('Signup successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = users_collection.find_one({'username': username})
        if user and check_password_hash(user['password'], password):
            session['username'] = username
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials or user does not exist. Please signup first!', 'error')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_files():
    if 'username' not in session:
        return redirect(url_for('login'))

    # Clear old temp files
    if os.path.exists(UPLOAD_FOLDER):
        shutil.rmtree(UPLOAD_FOLDER)
    os.makedirs(UPLOAD_FOLDER)

    files = request.files.getlist('files')
    if not files or all(file.filename == '' for file in files):
        flash('No files selected', 'error')
        return redirect(url_for('dashboard'))

    # Create organized structure
    organized_dir = os.path.join(UPLOAD_FOLDER, 'organized')
    os.makedirs(organized_dir)

    # Create category folders
    for category in FILE_TYPES.keys():
        os.makedirs(os.path.join(organized_dir, category), exist_ok=True)

    file_count = 0

    # Process each file
    for file in files:
        if file.filename == '':
            continue

        # Use webkitRelativePath if available, else filename
        relative_path = getattr(file, 'webkitRelativePath', None) or file.filename
        filename = secure_filename(os.path.basename(relative_path))
        _, ext = os.path.splitext(filename)
        ext = ext.lower()

        # Determine category
        category = "Others"
        for cat, extensions in FILE_TYPES.items():
            if ext in extensions:
                category = cat
                break

        # Handle duplicate filenames by adding counter
        base, ext_part = os.path.splitext(filename)
        counter = 1
        target_path = os.path.join(organized_dir, category, filename)
        while os.path.exists(target_path):
            new_filename = f"{base}_{counter}{ext_part}"
            target_path = os.path.join(organized_dir, category, new_filename)
            counter += 1

        try:
            file.save(target_path)
            file_count += 1
        except Exception as e:
            flash(f'Error saving file {filename}: {e}', 'error')
            continue

    if file_count == 0:
        flash('No valid files were uploaded', 'error')
        return redirect(url_for('dashboard'))

    # Create ZIP file
    zip_path = os.path.join(UPLOAD_FOLDER, 'organized_files.zip')
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(organized_dir):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, organized_dir)
                zipf.write(file_path, arcname)

    flash(f'Files organized successfully! {file_count} files processed.', 'success')
    return send_file(zip_path, as_attachment=True, download_name='organized_files.zip')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)