import tkinter as tk
import ttkbootstrap as ttk
from ttkbootstrap.dialogs import Messagebox
from widgets import WeatherCard, HeroCard, HourlyCard
from api import geocode_city, get_weather
from utils import create_scrollable_frame
from database import add_history, set_setting, get_setting, add_favorite, remove_favorite, is_favorite
import threading
from animations import LoadingSpinner
from config import logger
import datetime

class Dashboard(ttk.Frame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root
        
        # Fixed header for search
        search_frame = ttk.Frame(self, padding=(20, 20, 20, 10))
        search_frame.pack(fill="x", side="top")
        
        self.search_var = tk.StringVar(value=get_setting("last_city", get_setting("default_city", "London")))
        self.search_entry = ttk.Entry(search_frame, textvariable=self.search_var, font=("Segoe UI", 12))
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.search_entry.bind("<Return>", lambda e: self.load_weather())
        
        self.clear_btn = ttk.Button(search_frame, text="❌", bootstyle="secondary-link", command=self.clear_search)
        self.clear_btn.pack(side="left", padx=(0, 10))
        
        self.search_btn = ttk.Button(search_frame, text="🔍 Search", command=self.load_weather, bootstyle="primary")
        self.search_btn.pack(side="right")
        
        # Scrollable main area
        self.scroll_frame, self.canvas = create_scrollable_frame(self)
        
        self.spinner = LoadingSpinner(self.scroll_frame)
        
        self.result_frame = ttk.Frame(self.scroll_frame, padding=20)
        self.result_frame.pack(fill="both", expand=True)

        self.after(100, self.load_weather)

    def clear_search(self):
        self.search_var.set("")
        self.search_entry.focus()

    def load_weather(self, city=None):
        if city is None:
            city = self.search_var.get().strip()
        else:
            self.search_var.set(city)
            
        if not city: return
        
        self.search_btn.config(state="disabled")
        
        for widget in self.result_frame.winfo_children():
            widget.destroy()
            
        self.spinner.pack(pady=50)
        self.spinner.start()
        self.app_root.status_var.set(f"Fetching data for {city}...")
        
        threading.Thread(target=self._fetch_data, args=(city,), daemon=True).start()

    def _fetch_data(self, city):
        lat, lon, name, country = geocode_city(city)
        if lat is not None and lon is not None:
            data = get_weather(lat, lon)
            self.after(0, self._update_ui, name, country, data, city)
        else:
            self.after(0, self._show_error)

    def _show_error(self):
        self.spinner.stop()
        self.spinner.pack_forget()
        self.search_btn.config(state="normal")
        self.app_root.status_var.set("Error: City not found.")
        Messagebox.show_error("Could not find the city or fetch data. Please try again.", "Error")
        ttk.Label(self.result_frame, text="City not found or API error.", bootstyle="danger", font=("Segoe UI", 12)).pack()

    def _update_ui(self, name, country, data, search_term):
        self.spinner.stop()
        self.spinner.pack_forget()
        self.search_btn.config(state="normal")
        self.app_root.status_var.set("Ready")
        
        if not data:
            self._show_error()
            return
            
        add_history(search_term)
        set_setting("last_city", search_term)
        
        self.app_root.update_weather_data(name, data, search_term)

        current = data.get("current", {})
        hourly = data.get("hourly", {})
        daily = data.get("daily", {})
        
        # Hero section
        hero = HeroCard(self.result_frame, name, country, current, daily, self.app_root)
        hero.pack(fill="x", pady=(0, 20))
        
        # Stats Cards Grid
        grid_frame = ttk.Frame(self.result_frame)
        grid_frame.pack(fill="x", pady=(0, 20))
        
        # Row 1
        r1 = ttk.Frame(grid_frame)
        r1.pack(fill="x", pady=5)
        WeatherCard(r1, "Feels Like", f"{current.get('apparent_temperature', '--')}°", "🌡️").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r1, "Humidity", f"{current.get('relative_humidity_2m', '--')}%", "💧").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r1, "Wind Speed", f"{current.get('wind_speed_10m', '--')} km/h", "💨").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r1, "Pressure", f"{current.get('surface_pressure', '--')} hPa", "⏲️").pack(side="left", padx=5, fill="x", expand=True)
        
        # Row 2
        r2 = ttk.Frame(grid_frame)
        r2.pack(fill="x", pady=5)
        
        sunrise = "--:--"
        sunset = "--:--"
        if "sunrise" in daily and daily["sunrise"]:
            sunrise = daily["sunrise"][0].split("T")[1]
        if "sunset" in daily and daily["sunset"]:
            sunset = daily["sunset"][0].split("T")[1]
            
        WeatherCard(r2, "Sunrise", sunrise, "🌅").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r2, "Sunset", sunset, "🌇").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r2, "Cloud Cover", f"{current.get('cloud_cover', '--')}%", "☁️").pack(side="left", padx=5, fill="x", expand=True)
        WeatherCard(r2, "UV Index", f"{daily.get('uv_index_max', ['--'])[0]}", "☀️").pack(side="left", padx=5, fill="x", expand=True)
        
        # Hourly Forecast (Horizontal Scroll)
        ttk.Label(self.result_frame, text="24-Hour Forecast", font=("Segoe UI", 18, "bold")).pack(anchor="w", pady=(20, 10))
        
        hourly_container = ttk.Frame(self.result_frame)
        hourly_container.pack(fill="x", pady=(0, 20))
        
        h_scroll_frame, h_canvas = create_scrollable_frame(hourly_container, orient="horizontal")
        h_canvas.configure(height=140) # Fixed height for hourly cards
        
        times = hourly.get("time", [])
        temps = hourly.get("temperature_2m", [])
        codes = hourly.get("weather_code", [])
        probs = hourly.get("precipitation_probability", [])
        
        # Find current hour index to show next 24 hours
        current_time = datetime.datetime.now()
        start_idx = 0
        for i, t in enumerate(times):
            hour_dt = datetime.datetime.strptime(t, "%Y-%m-%dT%H:%M")
            if hour_dt > current_time:
                start_idx = max(0, i - 1)
                break
                
        for i in range(start_idx, min(start_idx + 24, len(times))):
            time_str = times[i].split("T")[1]
            temp = f"{temps[i]}°"
            code = codes[i] if i < len(codes) else 0
            prob = f"{probs[i]}%" if i < len(probs) else "0%"
            HourlyCard(h_scroll_frame, time_str, temp, code, prob).pack(side="left", padx=5)

