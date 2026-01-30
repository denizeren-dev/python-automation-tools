import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
import os

# --- CORE LOGIC ---
TARGET_SIZE = (1920, 1080) # Default to Full HD for demo

def resize_image(image_path, output_path):
    try:
        img = Image.open(image_path)
        resized_img = img.resize(TARGET_SIZE, resample=Image.Resampling.LANCZOS)
        resized_img = resized_img.convert('RGB')
        resized_img.save(output_path, 'JPEG', quality=95)
        return True, "Success"
    except Exception as e:
        return False, str(e)

# --- GUI CLASS ---
class ResizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Batch Image Resizer Tool")
        self.root.geometry("500x300")
        self.selected_files = []

        self.btn_select = ttk.Button(root, text="Select Images", command=self.select_files)
        self.btn_select.pack(pady=20, fill=tk.X)

        self.status_label = ttk.Label(root, text="Ready...")
        self.status_label.pack(pady=10)

    def select_files(self):
        self.selected_files = filedialog.askopenfilenames(filetypes=[("Images", "*.jpg *.png")])
        if self.selected_files:
            self.process_images()

    def process_images(self):
        save_dir = filedialog.askdirectory()
        if not save_dir: return
        
        for f in self.selected_files:
            out_name = os.path.join(save_dir, "resized_" + os.path.basename(f))
            resize_image(f, out_name)
        
        messagebox.showinfo("Done", "Processing Complete!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ResizerApp(root)
    root.mainloop()
