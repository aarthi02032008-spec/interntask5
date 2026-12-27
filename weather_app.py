import os
from datetime import datetime
from typing import Optional, Dict, Any

import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")
CURRENT_WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"
TIMEOUT = 10


def fetch_api_data(url: str, city: str) -> Optional[Dict[str, Any]]:
    """Request weather data from OpenWeather and return its JSON response."""
    if not API_KEY:
        print("API key missing. Add OPENWEATHER_KEY to your .env file.")
        return None

    params = {"q": city, "appid": API_KEY, "units": "metric"}

    try:
        response = requests.get(url, params=params, timeout=TIMEOUT)

        if response.status_code == 401:
            print("Invalid API key. Check your key in the .env file.")
            return None
        if response.status_code == 404:
            print(f"City '{city}' was not found. Check the spelling and try again.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.Timeout: