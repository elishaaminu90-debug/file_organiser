import os
import shutil
import hashlib
import json
import streamlit as st
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

LOG_FILE = "organizer_log.json"


# ------------------------------------------------------------
# Helper Functions
# ------------------------------------------------------------

def load_log():
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            return json.load(f)
    return {}


def save_log(data):
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)


def categorize_file_by_extension(filename):
    ext = filename.lower()

    if ext.endswith((".png", ".jpg", ".jpeg", ".gif", ".bmp")):
        return "Images"
    if ext.endswith((".mp4", ".mkv", ".avi", ".mov")):
        return "Videos"
    if ext.endswith((".mp3", ".wav", ".m4a")):
        return "Music"
    if ext.endswith((".pdf", ".docx", ".txt", ".pptx", ".xlsx")):
        return "Documents"
    if ext.endswith((".zip", ".rar", ".tar", ".7z")):
        return "Archives"
    return "Others"


def get_file_size_category(path):
    size_mb = os.path.getsize(path) / (1024 * 1024)

    if size_mb < 1:
        return "Small Files"
    elif size_mb < 50:
        return "Medium Files"
    else:
        return "Large Files"


def create_unique_path(dest):
    base, ext = os.path.splitext(dest)
    counter = 1

    while os.path.exists(dest):
        dest = f"{base}({counter}){ext}"
        counter += 1

    return dest


def preview_actions(folder):
    preview = {}
    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        if os.path.isfile(path):
            cat = categorize_file_by_extension(file)
            if cat not in preview:
                preview[cat] = []
            preview[cat].append(file)
    return preview


def organize_files(folder):
    if not os.path.exists(folder):
        return "❌ Folder does not exist!"

    moved_files = {}

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            category = categorize_file_by_extension(filename)
            dest_folder = os.path.join(folder, category)

            os.makedirs(dest_folder, exist_ok=True)

            dest_path = os.path.join(dest_folder, filename)
            dest_path = create_unique_path(dest_path)

            shutil.move(path, dest_path)

            moved_files[filename] = dest_path

    save_log({"last_action": moved_files})
    return f"✅ Organized {len(moved_files)} files."


def undo_last_action():
    log = load_log()

    if "last_action" not in log:
        return "❌ Nothing to undo."

    moved_files = log["last_action"]

    for original_name, new_path in moved_files.items():
        if os.path.exists(new_path):
            original_folder = os.path.dirname(os.path.dirname(new_path))
            original_path = os.path.join(original_folder, original_name)
            original_path = create_unique_path(original_path)

            shutil.move(new_path, original_path)

    save_log({})
    return "🔄 Undo successful!"


def find_duplicates(folder):
    hashes = {}
    duplicates = []

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if os.path.isfile(path):
            with open(path, "rb") as f:
                file_hash = hashlib.md5(f.read()).hexdigest()

            if file_hash in hashes:
                duplicates.append((file, hashes[file_hash]))
            else:
                hashes[file_hash] = file

    return duplicates


# ------------------------------------------------------------
# STREAMLIT UI
# ------------------------------------------------------------

st.set_page_config(page_title="Ultimate File Organizer", layout="wide")

st.title("📦 Ultimate File Organizer 2.0 (Streamlit Version)")
st.write("Clean your folders automatically with AI-powered organization!")

st.subheader("📁 Select Folder")

col1, col2, col3 = st.columns(3)

if col1.button("📥 Downloads"):
    st.session_state["folder"] = os.path.join(os.path.expanduser("~"), "Downloads")

if col2.button("🖥 Desktop"):
    st.session_state["folder"] = os.path.join(os.path.expanduser("~"), "Desktop")

if col3.button("📂 Documents"):
    st.session_state["folder"] = os.path.join(os.path.expanduser("~"), "Documents")

folder = st.text_input(
    "Or enter folder path manually:",
    value=st.session_state.get("folder", "")
)

if folder:
    if os.path.exists(folder):
        st.success(f"✅ Selected Folder: {folder}")
    else:
        st.error("❌ Folder does not exist")

if not folder:
    st.warning("⚠ Please enter a folder path above.")
    st.stop()

# ------------------------------------------------------------
# PREVIEW
# ------------------------------------------------------------

if st.button("🔍 Preview What Will Happen"):
    if os.path.exists(folder):
        preview = preview_actions(folder)
        st.subheader("📊 Preview Result")

        if not preview:
            st.info("Nothing to preview.")
        else:
            for category, files in preview.items():
                st.write(f"### 📁 {category}")
                st.write(files)
    else:
        st.error("Folder does not exist.")


# ------------------------------------------------------------
# ORGANIZE NOW
# ------------------------------------------------------------

if st.button("⚡ Organize Now"):
    result = organize_files(folder)
    st.success(result)


# ------------------------------------------------------------
# UNDO
# ------------------------------------------------------------

if st.button("🔄 Undo Last Action"):
    st.info(undo_last_action())


# ------------------------------------------------------------
# FIND DUPLICATES
# ------------------------------------------------------------

if st.button("🧯 Find Duplicate Files"):
    dups = find_duplicates(folder)
    st.subheader("Duplicate Files")

    if not dups:
        st.success("No duplicate files found.")
    else:
        for f1, f2 in dups:
            st.write(f"❗ `{f1}` and `{f2}` are duplicates")


# ------------------------------------------------------------
# Folder Summary
# ------------------------------------------------------------

st.subheader("📌 Folder Summary")

file_count = len([f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))])
folder_count = len([d for d in os.listdir(folder) if os.path.isdir(os.path.join(folder, d))])

col1, col2 = st.columns(2)
col1.metric("Files", file_count)
col2.metric("Folders", folder_count)

st.success("🎉 Streamlit UI Loaded Successfully!")
