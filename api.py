import requests
from config import logger

def geocode_city(city_name):
    url = f"https://nominatim.openstreetmap.org/search?q={city_name}&format=json&limit=1&addressdetails=1"
    headers = {"User-Agent": "WeatherVisionApp/1.1"}
    try:
        resp = requests.get(url, headers=headers, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        if data:
            item = data[0]
            lat = float(item['lat'])
            lon = float(item['lon'])
            display_name = item['display_name']
            address = item.get('address', {})
            country = address.get('country', '')
            return lat, lon, display_name, country
    except Exception as e:
        logger.error(f"Geocoding error for {city_name}: {e}")
    return None, None, None, None

def get_weather(lat, lon):
    url = (f"https://api.open-meteo.com/v1/forecast?"
           f"latitude={lat}&longitude={lon}&"
           f"current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,cloud_cover,pressure_msl,surface_pressure,wind_speed_10m,wind_direction_10m&"
           f"hourly=temperature_2m,relative_humidity_2m,weather_code,precipitation_probability&"
           f"daily=weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,uv_index_max,precipitation_probability_max&"
           f"timezone=auto&elevation=nan")
    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        logger.error(f"Weather API error at {lat},{lon}: {e}")
    return None
