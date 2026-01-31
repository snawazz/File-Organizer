import os
import shutil
import tkinter as tk
from tkinter import messagebox, filedialog, scrolledtext



IMAGES = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp",
    ".webp", ".tiff", ".tif", ".svg", ".ico",
    ".heic", ".heif", ".raw", ".psd"
}

VIDEOS = {
    ".mp4", ".mkv", ".avi", ".mov", ".wmv",
    ".flv", ".webm", ".mpeg", ".mpg", ".3gp",
    ".m4v"
}

AUDIOS = {
    ".mp3", ".wav", ".aac", ".flac", ".ogg",
    ".wma", ".m4a", ".opus", ".amr"
}

DOCUMENTS = {
    ".pdf", ".doc", ".docx", ".txt", ".rtf",
    ".odt", ".md", ".tex"
}

SPREADSHEETS = {
    ".xls", ".xlsx", ".csv", ".ods", ".tsv"
}

PRESENTATIONS = {
    ".ppt", ".pptx", ".odp", ".key"
}

ARCHIVES = {
    ".zip", ".rar", ".7z", ".tar", ".gz",
    ".bz2", ".xz", ".iso"
}

CODE_FILES = {
    ".py", ".pyw", ".pyi",".html", ".htm", ".css",
    ".js", ".ts", ".json", ".xml", ".java",
    ".c", ".cpp", ".rs", ".go", ".cs",
    ".php", ".rb", ".sh", ".bat", ".ps1",
    ".yml", ".yaml", ".sql", ".md"
}

EXECUTABLES = {
    ".exe", ".msi", ".apk", ".app", ".deb",
    ".rpm", ".bin"
}

DATABASES = {
    ".db", ".sqlite", ".sqlite3", ".mdb",
    ".accdb", ".sql"
}

CONFIGS = {
    ".ini", ".cfg", ".conf", ".env", ".log"
}

FOLDER_ALIASES = {
    "images": {"images", "image", "imgs", "img", "pictures", "pics", "photos"},
    "videos": {"videos", "video", "movies", "films"},
    "audios": {"music", "audio", "audios", "songs"},
    "documents": {"document", "documents", "docs"},
    "spreadsheets": {"spreadsheets"},
    "presentations": {"presentation", "ppt"},
    "archives": {"archives", "archive"},
    "codes": {"code", "codes", "src"},
    "configs": {"configs", "config"},
    "databases": {"database", "databases"},
    "executables": {"executable", "executables", "software"}
}

FILE_TYPES = {
    "images": IMAGES,
    "videos": VIDEOS,
    "audios": AUDIOS,
    "documents": DOCUMENTS,
    "spreadsheets": SPREADSHEETS,
    "presentations": PRESENTATIONS,
    "archives": ARCHIVES,
    "codes": CODE_FILES,
    "executables": EXECUTABLES,
    "databases": DATABASES,
    "configs": CONFIGS
}



def get_category(ext):
    for category, extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
    return None

def find_existing_folder(category, user_path):
    if category not in FOLDER_ALIASES:
        return None

    existing = {f.lower() for f in os.listdir(user_path)
                if os.path.isdir(os.path.join(user_path, f))}

    for alias in FOLDER_ALIASES[category]:
        if alias in existing:
            return alias
    return None


def log(msg):
    output.insert(tk.END, msg + "\n")
    output.see(tk.END)

def browse_folder():
    path = filedialog.askdirectory()
    if path:
        path_entry.delete(0, tk.END)
        path_entry.insert(0, path)

def organize():
    user_path = path_entry.get()

    if not user_path:
        messagebox.showerror("Error", "Please select a folder path")
        return

    try:
        if os.path.exists(user_path):
            if os.path.isfile(user_path):
                log("It is a file, give the folder path to organize content!")
            elif os.path.isdir(user_path):

                for item in os.listdir(user_path):
                    path = os.path.join(user_path, item)

                    if os.path.isfile(path):
                        filename, ext = os.path.splitext(item)
                        ext = ext.lower()

                        category = get_category(ext)
                        if not category:
                            continue

                        folder_exists = find_existing_folder(category, user_path)
                        src = os.path.join(user_path, item)

                        if folder_exists:
                            dst = os.path.join(user_path, folder_exists, item)
                        else:
                            dst_folder = os.path.join(user_path, category)
                            os.makedirs(dst_folder, exist_ok=True)
                            dst = os.path.join(dst_folder, item)

                        shutil.move(src, dst)
                        log(f"Moved: {item} → {category}")

                for entry in os.scandir(user_path):
                    if entry.is_dir():
                        with os.scandir(entry.path) as sub:
                            if not any(sub):
                                os.rmdir(entry.path)
                                log(f"Removed empty folder: {entry.name}")

                messagebox.showinfo(
                    "Success",
                    "Folder organized successfully!"
                )

        else:
            log("Path does not Exist!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


root = tk.Tk()
root.title("File Organizer")
root.geometry("600x330")

tk.Label(root, text="Select Folder Path:", font=("Arial", 11)).pack(pady=5)

path_frame = tk.Frame(root)
path_frame.pack(fill="x", padx=10)

path_entry = tk.Entry(path_frame)
path_entry.pack(side="left", fill="x", expand=True, padx=5)

tk.Button(path_frame, text="Browse", command=browse_folder).pack(side="right")

tk.Button(
    root,
    text="Organize Files",
    command=organize,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11)
).pack(pady=10)

output = scrolledtext.ScrolledText(root, height=15)
output.pack(fill="both", expand=True, padx=10, pady=5)

root.mainloop()
