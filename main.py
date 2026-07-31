import tkinter as tk
import ttkbootstrap as ttk
from sidebar import Sidebar
from dashboard import Dashboard
from history import History
from favorites import Favorites
from settings import Settings
from forecast import Forecast
from database import init_db, get_setting
from config import logger
from theme import get_current_theme, apply_theme
import datetime

class WeatherVisionApp(ttk.Window):
    def __init__(self):
        super().__init__(title="WeatherVision", size=(1280, 800))
        init_db()
        logger.info("Application Started")
        
        theme = get_current_theme()
        apply_theme(self, theme)
        
        # Status Bar
        self.status_bar = ttk.Frame(self, bootstyle="secondary")
        self.status_bar.pack(side="bottom", fill="x")
        
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(self.status_bar, textvariable=self.status_var, bootstyle="inverse-secondary", font=("Segoe UI", 9), padding=(10, 2)).pack(side="left")
        
        self.last_updated_var = tk.StringVar(value="Last Updated: Never")
        ttk.Label(self.status_bar, textvariable=self.last_updated_var, bootstyle="inverse-secondary", font=("Segoe UI", 9), padding=(10, 2)).pack(side="right")
        
        self.theme_status_var = tk.StringVar(value=f"Theme: {theme.capitalize()}")
        ttk.Label(self.status_bar, textvariable=self.theme_status_var, bootstyle="inverse-secondary", font=("Segoe UI", 9), padding=(10, 2)).pack(side="right", padx=10)
        
        self.sidebar = Sidebar(self, self.navigate)
        self.sidebar.pack(side="left", fill="y")
        
        self.main_content = ttk.Frame(self)
        self.main_content.pack(side="right", fill="both", expand=True)
        
        # Central weather data store
        self.current_weather_data = None
        self.current_city_name = None
        
        self.views = {
            "Dashboard": Dashboard(self.main_content, self),
            "Forecast": Forecast(self.main_content, self),
            "History": History(self.main_content, self.navigate),
            "Favorites": Favorites(self.main_content, self.navigate, self),
            "Settings": Settings(self.main_content, self)
        }
        
        self.current_view = None
        
        startup_page = get_setting("startup_page", "Dashboard")
        if startup_page not in self.views:
            startup_page = "Dashboard"
            
        self.sidebar.set_active(startup_page)
        self.navigate(startup_page)
        
    def navigate(self, view_name):
        if self.current_view:
            self.views[self.current_view].pack_forget()
            
        if view_name in self.views:
            if view_name == "History":
                self.views[view_name].load_history()
            elif view_name == "Favorites":
                self.views[view_name].load_favorites()
            elif view_name == "Forecast":
                self.views[view_name].update_forecast()
            self.views[view_name].pack(fill="both", expand=True)
            self.current_view = view_name
            
    def update_weather_data(self, name, data, search_term):
        self.current_weather_data = data
        self.current_city_name = name
        self.last_updated_var.set(f"Last Updated: {datetime.datetime.now().strftime('%H:%M:%S')}")
        
        # If currently on Forecast, update it
        if self.current_view == "Forecast":
            self.views["Forecast"].update_forecast()

if __name__ == "__main__":
    app = WeatherVisionApp()
    app.mainloop()
