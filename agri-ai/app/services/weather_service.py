"""
Live weather integration for AgriMind.
"""
import re
from typing import Dict, Optional

import requests

from app.config import config


class WeatherService:
    """Fetch current weather data from OpenWeatherMap."""

    OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    OPEN_METEO_GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or config.WEATHER_API_KEY

    def is_weather_query(self, query: str) -> bool:
        text = query.lower()
        has_weather_word = any(
            word in text for word in ("weather", "temperature", "rain", "humidity", "wind")
        )
        asks_live = any(word in text for word in ("live", "current", "today", "now"))
        return has_weather_word and asks_live

    def extract_location(self, query: str) -> Optional[str]:
        text = query.strip()
        patterns = [
            r"\b(?:weather|temperature|rain|humidity|wind)\s+(?:of|in|at|for)\s+(.+)$",
            r"\b(?:of|in|at|for)\s+([A-Za-z\s,.-]+)$",
        ]

        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                location = match.group(1).strip(" ?.!")
                location = re.sub(r"^(?:the\s+)?(?:city\s+of\s+)?", "", location, flags=re.IGNORECASE)
                return location or None

        return None

    def get_current_weather(self, location: str) -> Dict:
        try:
            return self._get_open_meteo_weather(location)
        except requests.RequestException:
            if not self.api_key:
                raise

        return self._get_openweather_weather(location)

    def _get_openweather_weather(self, location: str) -> Dict:
        response = requests.get(
            self.OPENWEATHER_URL,
            params={
                "q": location,
                "appid": self.api_key,
                "units": "metric",
            },
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
        data["provider"] = "openweathermap"
        return data

    def _get_open_meteo_weather(self, location: str) -> Dict:
        response = requests.get(
            self.OPEN_METEO_GEOCODING_URL,
            params={"name": location, "count": 1, "language": "en", "format": "json"},
            timeout=15,
        )
        response.raise_for_status()
        places = response.json().get("results") or []
        if not places:
            raise ValueError(f"Could not find weather location: {location}")

        place = places[0]
        weather_response = requests.get(
            self.OPEN_METEO_FORECAST_URL,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m,relative_humidity_2m,apparent_temperature,rain,weather_code,wind_speed_10m",
                "timezone": "auto",
            },
            timeout=15,
        )
        weather_response.raise_for_status()
        data = weather_response.json()
        data["provider"] = "open-meteo"
        data["place"] = place
        return data

    def format_current_weather(self, location: str, data: Dict) -> str:
        if data.get("provider") == "open-meteo":
            place = data.get("place", {})
            current = data.get("current", {})
            city = place.get("name") or location
            country = place.get("country_code") or place.get("country")
            place_name = f"{city}, {country}" if country else city
            description = self._describe_weather_code(current.get("weather_code"))

            return (
                f"Live weather for {place_name}: {description}. "
                f"Temperature is {current.get('temperature_2m', 'N/A')} C, "
                f"feels like {current.get('apparent_temperature', 'N/A')} C. "
                f"Humidity is {current.get('relative_humidity_2m', 'N/A')}%, "
                f"wind speed is {current.get('wind_speed_10m', 'N/A')} km/h, "
                f"and current rain is {current.get('rain', 0)} mm. "
                "For farming: check soil moisture before irrigation, avoid spraying during strong wind, "
                "and protect sensitive crops if rain or heat stress is expected."
            )

        city = data.get("name") or location
        country = data.get("sys", {}).get("country")
        place = f"{city}, {country}" if country else city
        weather = data.get("weather", [{}])[0]
        main = data.get("main", {})
        wind = data.get("wind", {})
        rain = data.get("rain", {})

        rainfall = rain.get("1h") or rain.get("3h") or 0
        description = weather.get("description", "current conditions")

        return (
            f"Live weather for {place}: {description}. "
            f"Temperature is {main.get('temp', 'N/A')} C, feels like {main.get('feels_like', 'N/A')} C. "
            f"Humidity is {main.get('humidity', 'N/A')}%, wind speed is {wind.get('speed', 'N/A')} m/s, "
            f"and recent rainfall is {rainfall} mm. "
            "For farming: check soil moisture before irrigation, avoid spraying during strong wind, "
            "and protect sensitive crops if rain or heat stress is expected."
        )

    def _describe_weather_code(self, code: Optional[int]) -> str:
        descriptions = {
            0: "clear sky",
            1: "mainly clear",
            2: "partly cloudy",
            3: "overcast",
            45: "fog",
            48: "depositing rime fog",
            51: "light drizzle",
            53: "moderate drizzle",
            55: "dense drizzle",
            61: "slight rain",
            63: "moderate rain",
            65: "heavy rain",
            80: "slight rain showers",
            81: "moderate rain showers",
            82: "violent rain showers",
            95: "thunderstorm",
        }
        return descriptions.get(code, "current conditions")


weather_service = WeatherService()
