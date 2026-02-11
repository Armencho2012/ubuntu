import tkinter as tk
import json
import os
from tkinter import simpledialog
from PIL import Image, ImageTk

# Small icon cache so we don't reload images for every click
_FILE_ICON_CACHE = {}
ICON_PATH = "assets/icons"
FILE_ICON_SIZE = 32


def _guess_icon_key(file_name: str):
    ext = os.path.splitext(file_name)[1].lower()
    if ext in [".pdf"]:
        return "file-pdf"
    if ext in [".doc", ".docx"]:
        return "file-doc"
    if ext in [".xls", ".xlsx", ".csv"]:
        return "file-xls"
    if ext in [".txt", ".md"]:
        return "file-txt"
    if ext in [".mp3", ".wav", ".flac"]:
        return "file-audio"
    if ext in [".mp4", ".mov", ".mkv"]:
        return "file-video"
    if ext in [".png", ".jpg", ".jpeg", ".gif"]:
        return "file-image"
    return "file-generic"


def _file_icon_image(key: str):
    if key in _FILE_ICON_CACHE:
        return _FILE_ICON_CACHE[key]
    path = os.path.join(ICON_PATH, f"{key}.png")
    img = Image.open(path).convert("RGBA")
    img = img.resize((FILE_ICON_SIZE, FILE_ICON_SIZE), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(img)
    _FILE_ICON_CACHE[key] = photo
    return photo

def folders():
    with open('files.json', 'r') as f:
        data = json.load(f)
    return data

def get_folder_by_name(folder_name):
    with open('files.json', 'r') as f:
        data = json.load(f)
    for folder in data:
        if folder["name"] == folder_name:
            return folder
    return None
def edit_file_content(file_info, window):
    def save_content():
        new_content = text_area.get("1.0", "end-1c")
        file_info["content"] = new_content
        with open('files.json', 'r') as f:
            data = json.load(f)
        for folder in data:
            for f_info in folder.get("file_data", []):
                if f_info["name"] == file_info["name"]:
                    f_info["content"] = new_content
                    break
        with open('files.json', 'w') as f:
            json.dump(data, f, indent=4)
        edit_window.destroy()
        refresh_folder_content(get_folder_by_name(file_info["name"].split('.')[0])["name"], window)
    edit_window = tk.Toplevel(window)
    edit_window.title(f"Edit: {file_info['name']}")
    edit_window.geometry("480x340")
    edit_window.configure(bg="#202124")

    content = file_info.get("content", "")

    save_btn = tk.Button(
        edit_window,
        text="Save",
        font=('Ubuntu', 11, 'bold'),
        bg="#3C4043",
        fg="#E8EAED",
        activebackground="#5F6368",
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        command=save_content,
        padx=12,
        pady=6,
    )
    save_btn.pack(side="top", pady=16)
    text_area = tk.Text(
        edit_window,
        wrap="word",
        bg="#1C1D22",
        fg="#E8EAED",
        insertbackground="#E8EAED",
        font=('Ubuntu', 11),
        relief="flat",
    )
    text_area.pack(fill="both", expand=True, padx=16, pady=16)
    text_area.insert("1.0", content)
def file_window(file_name):
    window = tk.Toplevel()
    window.title(f"File: {file_name}")
    window.geometry("480x340")
    window.configure(bg="#202124")

    with open('files.json', 'r') as f:
        data = json.load(f)

    for folder in data:
        for file_info in folder.get("file_data", []):
            if file_info["name"] == file_name:
                content = file_info.get("content", "No content available.")
                icon = _file_icon_image(_guess_icon_key(file_name))
                header = tk.Frame(window, bg="#202124")
                header.pack(fill="x", pady=(14, 6))
                icon_lbl = tk.Label(header, image=icon, bg="#202124")
                icon_lbl.image = icon
                icon_lbl.pack(side="left", padx=(16, 10))
                tk.Label(
                    header,
                    text=file_name,
                    font=('Ubuntu', 14, 'bold'),
                    fg="#E8EAED",
                    bg="#202124",
                ).pack(side="left")
                tk.Button(
                    header,
                    image=_file_icon_image("pencil-edit"),
                    bg="#202124",
                    activebackground="#202124",
                    bd=0,
                    relief="flat",
                    cursor="hand2",
                    command=lambda: edit_file_content(file_info, window),
                ).pack(side="right", padx=16)
                body = tk.Text(
                    window,
                    wrap="word",
                    bg="#1C1D22",
                    fg="#E8EAED",
                    insertbackground="#E8EAED",
                    font=('Ubuntu', 11),
                    relief="flat",
                    height=12,
                )
                body.pack(fill="both", expand=True, padx=16, pady=(4, 16))
                body.insert("1.0", content)
                body.configure(state="disabled")
                return content

    window.configure(bg="#202124")
    tk.Label(window, text=f"File: {file_name}", font=('Ubuntu', 14, 'bold'), bg="#202124", fg="#E8EAED").pack(pady=10)
    tk.Message(window, text="File not found.", width=380, bg="#202124", fg="#9AA0A6").pack(pady=10)
    return None

def refresh_folder_content(folder_name, window):
    for widget in window.winfo_children():
        widget.destroy()
    folder = get_folder_by_name(folder_name)
    if not folder:
        return
    window.configure(bg="#202124")
    label = tk.Label(window, text=f"{folder['name']}", font=('Ubuntu', 16, 'bold'), fg="#E8EAED", bg="#202124")
    label.pack(pady=12)

    content_frame = tk.Frame(window, bg="#202124")
    content_frame.pack(fill="both", expand=True, padx=12, pady=6)

    content = folder.get("content")
    if not content:
        tk.Label(content_frame, text="This folder is empty.", fg="#9AA0A6", bg="#202124").pack(pady=10)
    else:
        for item in content:
            icon = _file_icon_image(_guess_icon_key(item))
            row = tk.Frame(content_frame, bg="#2B2D33", bd=0, relief="flat")
            row.pack(fill="x", pady=4, padx=4)

            btn = tk.Button(
                row,
                image=icon,
                text=f"  {item}",
                compound="left",
                anchor="w",
                font=('Ubuntu', 11),
                bg="#2B2D33",
                fg="#E8EAED",
                activebackground="#353740",
                activeforeground="#E8EAED",
                bd=0,
                relief="flat",
                cursor="hand2",
                command=lambda item=item: file_window(item),
            )
            btn.image = icon
            btn.pack(fill="x", padx=10, pady=8)
    btn_create = tk.Button(
        window,
        text="＋  Create New File",
        font=('Ubuntu', 11, 'bold'),
        bg="#3C4043",
        fg="#E8EAED",
        activebackground="#5F6368",
        activeforeground="#FFFFFF",
        relief="flat",
        cursor="hand2",
        command=lambda: create_new_file(folder_name, window),
        padx=12,
        pady=6,
    )
    btn_create.pack(pady=(8, 14))

def create_new_file(folder_name, window):
    file_name = simpledialog.askstring("Input", "Enter file name:")
    if file_name:
        with open('files.json', 'r') as f:
            data = json.load(f)
        for folder in data:
            if folder["name"] == folder_name:
                if "content" not in folder or folder["content"] is None:
                    folder["content"] = []
                folder["content"].append(file_name)
                if "file_data" not in folder or folder["file_data"] is None:
                    folder["file_data"] = []
                folder["file_data"].append({"name": file_name, "content": "No content available."})

        with open('files.json', 'w') as f:
                    json.dump(data, f, indent=4)
        refresh_folder_content(folder_name, window)

def click_folder(folder):
    window = tk.Toplevel()
    window.title(folder["name"])
    window.geometry("400x400")
    refresh_folder_content(folder["name"], window)
