import tkinter as tk
from tkinter import filedialog, ttk, messagebox
import threading
import os
from converter import convert_images

class PhotoConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Photo Converter")
        self.root.geometry("500x300")
        
        self.folder_path = tk.StringVar()
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main Frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Photo to PNG Converter", font=("Helvetica", 16))
        title_label.pack(pady=(0, 20))
        
        # Folder Selection
        select_frame = ttk.Frame(main_frame)
        select_frame.pack(fill=tk.X, pady=10)
        
        self.path_entry = ttk.Entry(select_frame, textvariable=self.folder_path, state='readonly')
        self.path_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        select_btn = ttk.Button(select_frame, text="Select Folder", command=self.select_folder)
        select_btn.pack(side=tk.RIGHT)
        
        # Convert Button
        self.convert_btn = ttk.Button(main_frame, text="Start Conversion", command=self.start_conversion, state=tk.DISABLED)
        self.convert_btn.pack(pady=20)
        
        # Progress Bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.pack(fill=tk.X, pady=10)
        
        # Status Label
        self.status_label = ttk.Label(main_frame, text="Ready")
        self.status_label.pack()
        
    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.folder_path.set(folder)
            self.convert_btn.config(state=tk.NORMAL)
            self.status_label.config(text="Folder selected. Ready to convert.")
            
    def start_conversion(self):
        folder = self.folder_path.get()
        if not folder:
            return
            
        self.convert_btn.config(state=tk.DISABLED)
        self.status_label.config(text="Converting...")
        self.progress_var.set(0)
        
        # Run conversion in a separate thread to keep UI responsive
        threading.Thread(target=self.run_conversion, args=(folder,), daemon=True).start()
        
    def run_conversion(self, folder):
        try:
            convert_images(folder, self.update_progress)
            self.root.after(0, self.conversion_complete)
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Error", str(e)))
            self.root.after(0, self.reset_ui)
            
    def update_progress(self, current, total, filename):
        progress = (current / total) * 100
        self.root.after(0, lambda: self.progress_var.set(progress))
        self.root.after(0, lambda: self.status_label.config(text=f"Converting: {filename} ({current}/{total})"))
        
    def conversion_complete(self):
        messagebox.showinfo("Success", "All images converted successfully!")
        self.reset_ui()
        self.status_label.config(text="Conversion complete.")
        
    def reset_ui(self):
        self.convert_btn.config(state=tk.NORMAL)
