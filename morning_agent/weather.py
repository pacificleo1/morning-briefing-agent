import os
import requests


def get_bangalore_weather():
    """Fetch current weather for Bangalore from OpenWeatherMap."""
    api_key = os.environ.get("OPENWEATHER_API_KEY")
    if not api_key:
        return {"error": "OPENWEATHER_API_KEY not set"}

    try:
        resp = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": "Bangalore,IN",
                "appid": api_key,
                "units": "metric",
            },
            timeout=10,
        )
        resp.raise_for_status()
        data = resp.json()

        return {
            "temperature_c": data["main"]["temp"],
            "feels_like_c": data["main"]["feels_like"],
            "humidity_pct": data["main"]["humidity"],
            "description": data["weather"][0]["description"],
            "wind_speed_kmh": round(data["wind"]["speed"] * 3.6, 1),
            "temp_min_c": data["main"]["temp_min"],
            "temp_max_c": data["main"]["temp_max"],
        }
    except Exception as e:
        return {"error": str(e)}
