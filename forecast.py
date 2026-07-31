import tkinter as tk
import ttkbootstrap as ttk
from utils import create_scrollable_frame
import datetime
from widgets import get_weather_icon

class ForecastCard(ttk.Frame):
    def __init__(self, master, date_str, high, low, code, prob, sunrise, sunset, **kwargs):
        super().__init__(master, padding=2, bootstyle="secondary", **kwargs)
        inner = ttk.Frame(self, padding=20, bootstyle="default")
        inner.pack(fill="both", expand=True)
        
        dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        day_name = dt.strftime("%A")
        date_fmt = dt.strftime("%b %d")
        
        # Left side: Date and Icon
        left = ttk.Frame(inner)
        left.pack(side="left", fill="y", padx=(0, 20))
        
        ttk.Label(left, text=day_name, font=("Segoe UI", 16, "bold")).pack(anchor="w")
        ttk.Label(left, text=date_fmt, font=("Segoe UI", 12), bootstyle="secondary").pack(anchor="w")
        
        icon = get_weather_icon(code)
        ttk.Label(left, text=icon, font=("Segoe UI", 32)).pack(anchor="w", pady=(10, 0))
        
        # Middle: Temps
        mid = ttk.Frame(inner)
        mid.pack(side="left", fill="y", padx=20)
        
        ttk.Label(mid, text=f"High: {high}°", font=("Segoe UI", 14, "bold")).pack(anchor="w", pady=5)
        ttk.Label(mid, text=f"Low: {low}°", font=("Segoe UI", 14)).pack(anchor="w", pady=5)
        
        # Right: Extra info
        right = ttk.Frame(inner)
        right.pack(side="right", fill="y", padx=20)
        
        ttk.Label(right, text=f"💧 Rain Prob: {prob}%", font=("Segoe UI", 12)).pack(anchor="e", pady=2)
        ttk.Label(right, text=f"🌅 Sunrise: {sunrise.split('T')[1] if sunrise else '--'}", font=("Segoe UI", 12)).pack(anchor="e", pady=2)
        ttk.Label(right, text=f"🌇 Sunset: {sunset.split('T')[1] if sunset else '--'}", font=("Segoe UI", 12)).pack(anchor="e", pady=2)

class Forecast(ttk.Frame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root
        
        header = ttk.Frame(self, padding=20)
        header.pack(fill="x")
        
        self.title_var = tk.StringVar(value="7-Day Forecast")
        ttk.Label(header, textvariable=self.title_var, font=("Segoe UI", 24, "bold")).pack(side="left")
        
        self.scroll_frame, _ = create_scrollable_frame(self)
        self.list_frame = ttk.Frame(self.scroll_frame, padding=20)
        self.list_frame.pack(fill="both", expand=True)
        
        ttk.Label(self.list_frame, text="Select a city in Dashboard to view forecast...", font=("Segoe UI", 12)).pack()
        
    def update_forecast(self):
        data = self.app_root.current_weather_data
        city = self.app_root.current_city_name
        
        for widget in self.list_frame.winfo_children():
            widget.destroy()
            
        if not data or "daily" not in data:
            ttk.Label(self.list_frame, text="No forecast data available. Please search a city in Dashboard.", font=("Segoe UI", 12)).pack()
            self.title_var.set("7-Day Forecast")
            return
            
        self.title_var.set(f"7-Day Forecast for {city}")
        
        daily = data["daily"]
        times = daily.get("time", [])
        highs = daily.get("temperature_2m_max", [])
        lows = daily.get("temperature_2m_min", [])
        codes = daily.get("weather_code", [])
        probs = daily.get("precipitation_probability_max", [])
        sunrises = daily.get("sunrise", [])
        sunsets = daily.get("sunset", [])
        
        for i in range(len(times)):
            t = times[i]
            high = highs[i] if i < len(highs) else '--'
            low = lows[i] if i < len(lows) else '--'
            code = codes[i] if i < len(codes) else 0
            prob = probs[i] if i < len(probs) else 0
            sr = sunrises[i] if i < len(sunrises) else None
            ss = sunsets[i] if i < len(sunsets) else None
            
            ForecastCard(self.list_frame, t, high, low, code, prob, sr, ss).pack(fill="x", pady=10)
