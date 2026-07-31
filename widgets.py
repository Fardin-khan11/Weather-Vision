import tkinter as tk
import ttkbootstrap as ttk
import datetime
from database import is_favorite, add_favorite, remove_favorite

class WeatherCard(ttk.Frame):
    def __init__(self, master, title, value, icon_text="", **kwargs):
        super().__init__(master, padding=2, bootstyle="secondary", **kwargs)
        inner = ttk.Frame(self, padding=20, bootstyle="default")
        inner.pack(fill="both", expand=True)
        
        header = ttk.Frame(inner)
        header.pack(fill="x")
        if icon_text:
            ttk.Label(header, text=icon_text, font=("Segoe UI", 16)).pack(side="left", padx=(0, 5))
            
        ttk.Label(header, text=title, font=("Segoe UI", 10, "bold"), bootstyle="secondary").pack(side="left")
        
        self.val_lbl = ttk.Label(inner, text=value, font=("Segoe UI", 20, "bold"))
        self.val_lbl.pack(anchor="w", pady=(10, 0))

class HeroCard(ttk.Frame):
    def __init__(self, master, city_name, country, current_data, daily_data, app_root, **kwargs):
        super().__init__(master, padding=2, bootstyle="primary", **kwargs)
        inner = ttk.Frame(self, padding=30, bootstyle="primary")
        inner.pack(fill="both", expand=True)
        
        self.city_name = city_name
        self.app_root = app_root
        
        top_frame = ttk.Frame(inner, bootstyle="primary")
        top_frame.pack(fill="x")
        
        ttk.Label(top_frame, text=f"{city_name}{', ' + country if country else ''}", font=("Segoe UI", 32, "bold"), bootstyle="inverse-primary").pack(side="left")
        
        self.fav_btn = ttk.Button(top_frame, text="⭐" if is_favorite(city_name) else "☆", bootstyle="primary-link", command=self.toggle_favorite)
        self.fav_btn.pack(side="left", padx=(10, 0))
        
        now = datetime.datetime.now()
        ttk.Label(top_frame, text=now.strftime("%A, %B %d | %H:%M"), font=("Segoe UI", 14), bootstyle="inverse-primary").pack(side="right")
        
        temp = current_data.get('temperature_2m', '--')
        code = current_data.get('weather_code', 0)
        
        main_content = ttk.Frame(inner, bootstyle="primary")
        main_content.pack(fill="x", pady=(20, 0))
        
        ttk.Label(main_content, text=f"{temp}°", font=("Segoe UI", 72, "bold"), bootstyle="inverse-primary").pack(side="left")
        
        right_info = ttk.Frame(main_content, bootstyle="primary")
        right_info.pack(side="left", padx=(30, 0), anchor="s", pady=(0, 15))
        
        desc, icon = self.get_weather_desc(code)
        
        ttk.Label(right_info, text=f"{icon} {desc}", font=("Segoe UI", 24, "bold"), bootstyle="inverse-primary").pack(anchor="w")
        
        high = daily_data.get('temperature_2m_max', ['--'])[0]
        low = daily_data.get('temperature_2m_min', ['--'])[0]
        ttk.Label(right_info, text=f"H: {high}°  L: {low}°", font=("Segoe UI", 14), bootstyle="inverse-primary").pack(anchor="w", pady=(5, 0))

    def toggle_favorite(self):
        if is_favorite(self.city_name):
            remove_favorite(self.city_name)
            self.fav_btn.config(text="☆")
        else:
            add_favorite(self.city_name)
            self.fav_btn.config(text="⭐")

    def get_weather_desc(self, code):
        codes = {
            0: ("Clear sky", "☀️"),
            1: ("Mainly clear", "🌤️"),
            2: ("Partly cloudy", "⛅"),
            3: ("Overcast", "☁️"),
            45: ("Fog", "🌫️"),
            48: ("Depositing rime fog", "🌫️"),
            51: ("Light Drizzle", "🌧️"),
            53: ("Moderate Drizzle", "🌧️"),
            55: ("Dense Drizzle", "🌧️"),
            56: ("Light Freezing Drizzle", "🌧️"),
            57: ("Dense Freezing Drizzle", "🌧️"),
            61: ("Light Rain", "🌦️"),
            63: ("Moderate Rain", "🌧️"),
            65: ("Heavy Rain", "🌧️"),
            66: ("Light Freezing Rain", "🌧️"),
            67: ("Heavy Freezing Rain", "🌧️"),
            71: ("Slight Snow", "❄️"),
            73: ("Moderate Snow", "❄️"),
            75: ("Heavy Snow", "❄️"),
            77: ("Snow Grains", "❄️"),
            80: ("Slight Rain Showers", "🌦️"),
            81: ("Moderate Rain Showers", "🌧️"),
            82: ("Violent Rain Showers", "🌧️"),
            85: ("Slight Snow Showers", "❄️"),
            86: ("Heavy Snow Showers", "❄️"),
            95: ("Thunderstorm", "⛈️"),
            96: ("Thunderstorm with slight hail", "⛈️"),
            99: ("Thunderstorm with heavy hail", "⛈️")
        }
        return codes.get(code, ("Unknown", "☁️"))

def get_weather_icon(code):
    codes = {
        0: "☀️", 1: "🌤️", 2: "⛅", 3: "☁️", 45: "🌫️", 48: "🌫️",
        51: "🌧️", 53: "🌧️", 55: "🌧️", 56: "🌧️", 57: "🌧️", 
        61: "🌦️", 63: "🌧️", 65: "🌧️", 66: "🌧️", 67: "🌧️",
        71: "❄️", 73: "❄️", 75: "❄️", 77: "❄️",
        80: "🌦️", 81: "🌧️", 82: "🌧️", 85: "❄️", 86: "❄️",
        95: "⛈️", 96: "⛈️", 99: "⛈️"
    }
    return codes.get(code, "☁️")

class HourlyCard(ttk.Frame):
    def __init__(self, master, time_str, temp_str, code, prob, **kwargs):
        super().__init__(master, padding=1, bootstyle="secondary", **kwargs)
        inner = ttk.Frame(self, padding=15, bootstyle="default")
        inner.pack(fill="both", expand=True)
        
        ttk.Label(inner, text=time_str, font=("Segoe UI", 10)).pack()
        
        icon = get_weather_icon(code)
        ttk.Label(inner, text=icon, font=("Segoe UI", 24)).pack(pady=(5, 5))
        
        ttk.Label(inner, text=temp_str, font=("Segoe UI", 16, "bold")).pack()
        
        ttk.Label(inner, text=f"💧 {prob}", font=("Segoe UI", 8), bootstyle="info").pack(pady=(5, 0))

class SettingsCard(ttk.Frame):
    def __init__(self, master, title, **kwargs):
        super().__init__(master, padding=1, bootstyle="secondary", **kwargs)
        inner = ttk.Frame(self, padding=20, bootstyle="default")
        inner.pack(fill="both", expand=True)
        
        ttk.Label(inner, text=title, font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=(0, 15))
        ttk.Separator(inner).pack(fill="x", pady=(0, 15))
        
        self.content = ttk.Frame(inner)
        self.content.pack(fill="both", expand=True)
