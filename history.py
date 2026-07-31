import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox
from database import get_history, clear_history
from utils import create_scrollable_frame

class History(ttk.Frame):
    def __init__(self, master, navigate_callback, **kwargs):
        super().__init__(master, **kwargs)
        self.navigate = navigate_callback
        
        header = ttk.Frame(self, padding=20)
        header.pack(fill="x")
        ttk.Label(header, text="Search History", font=("Segoe UI", 24, "bold")).pack(side="left")
        ttk.Button(header, text="🗑️ Clear History", bootstyle="danger", command=self.clear).pack(side="right")
        
        self.scroll_frame, _ = create_scrollable_frame(self)
        self.list_frame = ttk.Frame(self.scroll_frame, padding=20)
        self.list_frame.pack(fill="both", expand=True)
        
    def load_history(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()
            
        records = get_history()
        if not records:
            ttk.Label(self.list_frame, text="No history yet.", font=("Segoe UI", 12)).pack()
            return
            
        for city, ts in records:
            f = ttk.Frame(self.list_frame, padding=1, bootstyle="secondary")
            f.pack(fill="x", pady=5)
            inner = ttk.Frame(f, padding=15, bootstyle="default")
            inner.pack(fill="both", expand=True)
            
            ttk.Label(inner, text=f"{city}", font=("Segoe UI", 14, "bold")).pack(side="left")
            ttk.Label(inner, text=f"{ts}", font=("Segoe UI", 10), bootstyle="secondary").pack(side="right")
            
    def clear(self):
        result = Messagebox.yesno("Are you sure you want to clear your search history?", "Clear History")
        if result == "Yes":
            clear_history()
            self.load_history()
