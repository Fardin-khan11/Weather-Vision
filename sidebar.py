import tkinter as tk
import ttkbootstrap as ttk

class Sidebar(ttk.Frame):
    def __init__(self, master, navigate_callback, **kwargs):
        super().__init__(master, padding=0, bootstyle="dark", width=300, **kwargs)
        self.pack_propagate(False) # Keep fixed width
        self.navigate = navigate_callback
        
        header_frame = ttk.Frame(self, bootstyle="dark", padding=20)
        header_frame.pack(fill="x", pady=(0, 20))
        
        ttk.Label(header_frame, text="⛅ WeatherVision", font=("Segoe UI", 18, "bold"), bootstyle="inverse-dark").pack(side="left")
        
        self.nav_items = {
            "Dashboard": "🏠",
            "Forecast": "📅",
            "History": "🕒",
            "Favorites": "⭐",
            "Settings": "⚙️"
        }
        self.buttons = {}
        
        for item, icon in self.nav_items.items():
            btn = ttk.Button(self, text=f"  {icon}  {item}", bootstyle="dark", command=lambda i=item: self._on_nav_click(i))
            btn.pack(fill="x", pady=2, padx=10)
            self.buttons[item] = btn
            
            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: self._on_enter(b))
            btn.bind("<Leave>", lambda e, b=btn: self._on_leave(b))
            
        ttk.Label(self, text="v1.0.0", font=("Segoe UI", 8), bootstyle="inverse-dark").pack(side="bottom", pady=20)
        self.current_active = None

    def _on_enter(self, btn):
        if self.current_active and self.buttons[self.current_active] == btn:
            return
        btn.configure(bootstyle="secondary")

    def _on_leave(self, btn):
        if self.current_active and self.buttons[self.current_active] == btn:
            return
        btn.configure(bootstyle="dark")

    def _on_nav_click(self, item):
        self.set_active(item)
        self.navigate(item)
        
    def set_active(self, item):
        if self.current_active:
            self.buttons[self.current_active].configure(bootstyle="dark")
        self.current_active = item
        self.buttons[item].configure(bootstyle="primary")
