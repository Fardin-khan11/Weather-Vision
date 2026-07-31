import tkinter as tk
import ttkbootstrap as ttk

class LoadingSpinner(ttk.Frame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)
        self.label = ttk.Label(self, text="⏳ Loading...", font=("Segoe UI", 14, "bold"), bootstyle="primary")
        self.label.pack(expand=True)
        self._step = 0
        self._running = False
        
    def start(self):
        self._running = True
        self._animate()
        
    def stop(self):
        self._running = False
        
    def _animate(self):
        if not self._running:
            return
        dots = "." * (self._step % 4)
        self.label.config(text=f"⏳ Loading{dots}")
        self._step += 1
        self.after(400, self._animate)
