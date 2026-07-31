import tkinter as tk
import ttkbootstrap as ttk
from utils import create_scrollable_frame
from database import get_favorites, remove_favorite

class Favorites(ttk.Frame):
    def __init__(self, master, navigate_callback, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.navigate = navigate_callback
        self.app_root = app_root
        
        header = ttk.Frame(self, padding=20)
        header.pack(fill="x")
        ttk.Label(header, text="⭐ Favorites", font=("Segoe UI", 24, "bold")).pack(side="left")
        
        self.scroll_frame, _ = create_scrollable_frame(self)
        self.list_frame = ttk.Frame(self.scroll_frame, padding=20)
        self.list_frame.pack(fill="both", expand=True)
        
    def load_favorites(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()
            
        cities = get_favorites()
        if not cities:
            ttk.Label(self.list_frame, text="You have no favorites yet.", font=("Segoe UI", 12)).pack()
            return
            
        for city in cities:
            f = ttk.Frame(self.list_frame, padding=1, bootstyle="secondary")
            f.pack(fill="x", pady=5)
            
            inner = ttk.Frame(f, padding=15, bootstyle="default")
            inner.pack(fill="both", expand=True)
            
            ttk.Label(inner, text=city, font=("Segoe UI", 16, "bold")).pack(side="left")
            
            btn_frame = ttk.Frame(inner)
            btn_frame.pack(side="right")
            
            open_btn = ttk.Button(btn_frame, text="Open", bootstyle="success", command=lambda c=city: self.open_favorite(c))
            open_btn.pack(side="left", padx=5)
            
            rem_btn = ttk.Button(btn_frame, text="Remove", bootstyle="danger", command=lambda c=city: self.remove_city(c))
            rem_btn.pack(side="left", padx=5)
            
    def open_favorite(self, city):
        self.navigate("Dashboard")
        self.app_root.views["Dashboard"].load_weather(city)
        self.app_root.sidebar.set_active("Dashboard")

    def remove_city(self, city):
        remove_favorite(city)
        self.load_favorites()
