import tkinter as tk
from PIL import Image, ImageTk
from desktop_applications import folders
# --- Himnakan Patuhan ---
root = tk.Tk()
monitor_width = root.winfo_screenwidth()
monitor_height = root.winfo_screenheight()
root.geometry(f'{monitor_width}x{monitor_height}+0+0')
root.title('Ubuntu GUI copy')
# --- bg nkar ---
bg_pil_image = Image.open('assets/bgs/wave-Dark.jpeg')
bg_pil_image = bg_pil_image.resize((monitor_width, monitor_height), Image.Resampling.LANCZOS)
bg_image = ImageTk.PhotoImage(bg_pil_image)
bg_label = tk.Label(root, image=bg_image)
bg_label.image = bg_image 
bg_label.place(x=0, y=0, relwidth=1, relheight=1)
# --- ubuntu logo & text---
logo_pil_image = Image.open('assets/icons/ubuntu-logo.png')
logo_pil_image = logo_pil_image.resize((90,90), Image.Resampling.LANCZOS)
logo_image = ImageTk.PhotoImage(logo_pil_image)
logo_label = tk.Label(root, image=logo_image, bg='#383838')
logo_label.image = logo_image 
logo_label.place(x=monitor_width/2-200, y=25)
text_label = tk.Label(root, text='Ubuntu', font=('Ubuntu', 40), fg="#7C7C7C", bg='#383838')
text_label.place(x=monitor_width/2-100, y=40)
# --- desktop folders ---
folder_list = folders()
for index, folder in enumerate(folder_list):
    folder_pil_image = Image.open(f'assets/icons/{folder["icon"]}.png')
    # file example: assets/icons/
    folder_pil_image = folder_pil_image.resize((64,64), Image.Resampling.LANCZOS)
    folder_image = ImageTk.PhotoImage(folder_pil_image)
    folder_label = tk.Label(root, image=folder_image, bg='#383838')
    folder_label.image = folder_image 
    folder_label.place(x=50, y=150 + index*100)
    folder_text_label = tk.Label(root, text=folder["name"], font=('Ubuntu', 12), fg="#FFFFFF", bg='#383838')
    folder_text_label.place(x=50, y=220 + index*100)

root.mainloop()