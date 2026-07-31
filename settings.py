import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox
from utils import create_scrollable_frame
from theme import get_available_themes, apply_theme
from database import set_setting, get_setting, clear_history, clear_all_settings
import os
from widgets import SettingsCard

class Settings(ttk.Frame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, padding=20, **kwargs)
        self.app_root = app_root
        
        header = ttk.Frame(self)
        header.pack(fill="x", pady=(0, 20))
        ttk.Label(header, text="⚙️ Settings", font=("Segoe UI", 24, "bold")).pack(side="left")
        
        self.scroll_frame, _ = create_scrollable_frame(self)
        
        # Appearance Card
        app_card = SettingsCard(self.scroll_frame, "Appearance")
        app_card.pack(fill="x", pady=10)
        
        themes = get_available_themes()
        self.theme_var = tk.StringVar(value=get_setting("theme", "darkly"))
        
        ttk.Label(app_card.content, text="Application Theme", font=("Segoe UI", 12)).pack(anchor="w")
        
        theme_combo = ttk.Combobox(app_card.content, textvariable=self.theme_var, values=themes, state="readonly", font=("Segoe UI", 10))
        theme_combo.pack(fill="x", pady=(5, 15))
        theme_combo.bind("<<ComboboxSelected>>", self._preview_theme)
        
        # Preferences Card
        pref_card = SettingsCard(self.scroll_frame, "Preferences")
        pref_card.pack(fill="x", pady=10)
        
        self.startup_var = tk.StringVar(value=get_setting("startup_page", "Dashboard"))
        ttk.Label(pref_card.content, text="Startup Page", font=("Segoe UI", 12)).pack(anchor="w")
        startup_combo = ttk.Combobox(pref_card.content, textvariable=self.startup_var, values=["Dashboard", "Forecast", "Favorites", "History"], state="readonly", font=("Segoe UI", 10))
        startup_combo.pack(fill="x", pady=(5, 15))
        
        self.default_city_var = tk.StringVar(value=get_setting("default_city", "London"))
        ttk.Label(pref_card.content, text="Default City", font=("Segoe UI", 12)).pack(anchor="w")
        ttk.Entry(pref_card.content, textvariable=self.default_city_var, font=("Segoe UI", 10)).pack(fill="x", pady=(5, 15))
        
        self.remember_var = tk.StringVar(value=get_setting("remember_last", "true"))
        ttk.Checkbutton(pref_card.content, text="Remember Last Searched City", variable=self.remember_var, onvalue="true", offvalue="false", bootstyle="round-toggle").pack(anchor="w")
        
        # Data & System Card
        data_card = SettingsCard(self.scroll_frame, "Data & System")
        data_card.pack(fill="x", pady=10)
        
        btn_row1 = ttk.Frame(data_card.content)
        btn_row1.pack(fill="x", pady=5)
        ttk.Button(btn_row1, text="Clear Search History", bootstyle="warning-outline", command=self._clear_history).pack(side="left", padx=(0, 10))
        ttk.Button(btn_row1, text="Restore Default Settings", bootstyle="danger-outline", command=self._restore_defaults).pack(side="left")
        
        btn_row2 = ttk.Frame(data_card.content)
        btn_row2.pack(fill="x", pady=5)
        ttk.Button(btn_row2, text="Open Data Folder", bootstyle="info-outline", command=self._open_data_folder).pack(side="left", padx=(0, 10))
        
        # Save Button at the bottom
        ttk.Button(self.scroll_frame, text="💾 Save Settings", bootstyle="success", command=self.save_settings, padding=(20, 10)).pack(anchor="e", pady=20)
        
    def _preview_theme(self, event=None):
        theme = self.theme_var.get()
        apply_theme(self.app_root, theme)
        self.app_root.theme_status_var.set(f"Theme: {theme.capitalize()} (Preview)")

    def save_settings(self):
        theme = self.theme_var.get()
        set_setting("theme", theme)
        set_setting("startup_page", self.startup_var.get())
        set_setting("default_city", self.default_city_var.get())
        set_setting("remember_last", self.remember_var.get())
        
        apply_theme(self.app_root, theme)
        self.app_root.theme_status_var.set(f"Theme: {theme.capitalize()}")
        
        Messagebox.show_info("Settings saved successfully.", "Success")

    def _clear_history(self):
        if Messagebox.show_question("Are you sure you want to clear search history?", "Confirm"):
            clear_history()
            Messagebox.show_info("Search history cleared.", "Success")
            
    def _restore_defaults(self):
        if Messagebox.show_question("Restore all settings to default?", "Confirm"):
            clear_all_settings()
            self.theme_var.set("darkly")
            self.startup_var.set("Dashboard")
            self.default_city_var.set("London")
            self.remember_var.set("true")
            self.save_settings()
            
    def _open_data_folder(self):
        import platform
        import subprocess
        from constants import DB_PATH
        
        folder = os.path.dirname(DB_PATH)
        if platform.system() == "Windows":
            os.startfile(folder)
        elif platform.system() == "Darwin":
            subprocess.Popen(["open", folder])
        else:
            subprocess.Popen(["xdg-open", folder])
