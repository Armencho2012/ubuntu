import tkinter as tk
from PIL import Image, ImageTk, ImageEnhance
from desktop_applications import folders, click_folder

ICON_SIZE = 96
ICON_Y = 430
TEXT_Y = ICON_Y + 110


def load_icon(name: str, size: int = ICON_SIZE) -> ImageTk.PhotoImage:
    """Load, upscale, slightly sharpen, and convert an icon to a PhotoImage."""
    pil_image = Image.open(f'assets/icons/{name}.png').convert("RGBA")
    pil_image = pil_image.resize((size, size), Image.Resampling.LANCZOS)
    pil_image = ImageEnhance.Sharpness(pil_image).enhance(1.2)
    return ImageTk.PhotoImage(pil_image)
root = tk.Tk()
monitor_width = root.winfo_screenwidth()
monitor_height = root.winfo_screenheight()
root.geometry(f'{monitor_width}x{monitor_height}+0+0')
root.title('Ubuntu GUI copy')

bg_pil_image = Image.open('assets/bgs/wave-Dark.jpeg')
bg_pil_image = bg_pil_image.resize((monitor_width, monitor_height), Image.Resampling.LANCZOS)
bg_image = ImageTk.PhotoImage(bg_pil_image)
bg_label = tk.Label(root, image=bg_image)
bg_label.image = bg_image
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

logo_image = load_icon('ubuntu-logo', size=96)
logo_label = tk.Label(root, image=logo_image, bg='#383838')
logo_label.image = logo_image
logo_label.place(x=monitor_width / 2 - 200, y=25)

text_label = tk.Label(root, text='Ubuntu', font=('Ubuntu', 40), fg="#7C7C7C", bg='#383838')
text_label.place(x=monitor_width / 2 - 100, y=40)

folder_list = folders()
for index, folder in enumerate(folder_list):
    folder_image = load_icon(folder["icon"], size=ICON_SIZE)
    folder_label = tk.Button(
        root,
        image=folder_image,
        bg='#383838',
        command=lambda f=folder: click_folder(f),
        cursor="hand2",
        activebackground="#000000",
        relief=tk.GROOVE,
        borderwidth=1,
    )
    folder_label.image = folder_image
    folder_label.place(x=300 + index * 250, y=ICON_Y)

    folder_text_label = tk.Label(root, text=folder["name"], font=('Ubuntu', 12), fg="#FFFFFF", bg='#383838')
    folder_text_label.place(x=300 + index * 250, y=TEXT_Y)

root.mainloop()
