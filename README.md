 Ultimate File Organizer 2.0
A powerful, smart, all-in-one file management and automation tool — built with Python.

🚀 Ultimate File Organizer 2.0 automatically organizes your files by type, size, date, and even AI-detected keywords.
It prevents overwriting, can undo actions, watches folders in real-time, detects duplicates, and logs every operation.

Ideal for programmers, students, office workers, and anyone who wants a clean folder automatically.

✨ Features
🔍 Smart Categorization

Automatically organizes files into:

Images
Videos
Documents
Music
Archives
Custom extension-based folders
AI keyword-detected categories (e.g., "invoice → Documents")
📁 Preview Mode

See exactly what will happen before organizing anything.

🔄 Undo System

Made a mistake?
Undo the last organization — fully restores all moved files using the saved log.

🧠 AI Keyword Categorizer

Reads filenames and guesses categories based on keywords:

invoice.pdf → Documents
selfie.png → Images
beat_mix.mp3 → Music
🧮 Duplicate File Finder

Finds and lists duplicate files using MD5 hashing.

⚡ Auto-Watch Folder

Automatically organizes files the moment they appear in the folder.

🛡️ Overwrite Protection

Files are never overwritten.
If a file already exists, it creates:

file(1).txt
file(2).txt
🗂 Organizes by Date

Sorts files into:

/2024/January/
📏 Organizes by Size

Sort files by:

Small (0–1MB)
Medium (1–50MB)
Large (50MB+)
📜 Detailed Log System

Every move is saved to organizer_log.json so actions can be reversed.

📸 Screenshots (Optional for GitHub)

(Add your own screenshots here if you want)
Example folders after organizing:

Images/
Documents/
Videos/
Music/
Others/
🚀 Installation

1. Clone the Repository
git clone <https://github.com/yourusername/ultimate-file-organizer.git>
cd ultimate-file-organizer
2. Install Dependencies
pip install watchdog
▶️ Usage

Run the program:

python ultimate_file_organizer.py

You will be asked for a folder path:

📂 Enter folder path:

Then you’ll see:

1. Preview Actions
2. Organize Now
3. Undo Last Action
4. Find Duplicate Files
5. Auto-Watch Folder
6. Exit
💡 Examples
Preview what will happen
1 → Preview
Organize the folder instantly
2 → Organize Now
Undo (restore)
3 → Undo Last Action
Scan for duplicate files
4 → Duplicate Finder
Watch the folder live
5 → Auto-Watch Folder
