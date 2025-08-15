# Home Directory File Collector

A Python-based tool to collect specific file types from a target Linux user's home directory.  
Useful for backup, file migration, or penetration testing scenarios.

---

## 📌 Features
- Scans the `/home/<username>` directory.
- Collects files based on predefined extensions.
- Preserves original file metadata (timestamps, permissions).
- Stores collected files in a `Collected_Files` folder in the script’s directory.
- Simple and portable — **no extra Python packages required**.

---

## 🗂 Supported File Types
- **Text**: `.txt`, `.doc`, `.docx`, `.pdf`
- **Audio**: `.mp3`, `.wav`, `.aac`, `.flac`
- **Video**: `.mp4`, `.avi`, `.mkv`, `.mov`
- **Images**: `.jpg`, `.jpeg`, `.png`, `.gif`

