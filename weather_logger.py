#!/usr/bin/env python3
"""Fetch current weather for a city and append it to a local JSON history log."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

HISTORY_FILE = Path("weather_history.json")
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

CITY_COORDINATES = {
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
    "miami": (25.7617, -80.1918),
    "paris": (48.8566, 2.3522),
}


def resolve_city(city_name: str) -> tuple[str, float, float]:
    """Map a city name to display name and coordinates."""
    key = city_name.strip().lower()
    if key not in CITY_COORDINATES:
        supported = ", ".join(sorted(name.title() for name in CITY_COORDINATES))
        raise ValueError(
            f"Unsupported city '{city_name}'. "
            f"Please choose one of: {supported}."
        )
    lat, lon = CITY_COORDINATES[key]
    return city_name.strip().title(), lat, lon


def fetch_weather(latitude: float, longitude: float) -> dict:
    """Request current temperature and wind speed from Open-Meteo."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
    }
    response = requests.get(OPEN_METEO_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    current = data.get("current")
    if not current:
        raise ValueError("Unexpected API response: missing 'current' weather data.")

    return {
        "temperature_c": current["temperature_2m"],
        "wind_speed_kmh": current["wind_speed_10m"],
    }


def load_history(path: Path) -> list:
    """Load existing weather history, or start a new list."""
    if not path.exists():
        return []
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
        if isinstance(data, list):
            return data
    except (json.JSONDecodeError, OSError):
        pass
    return []


def append_history(path: Path, entry: dict) -> None:
    """Append a weather entry and write the history file."""
    history = load_history(path)
    history.append(entry)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(history, handle, indent=2)
        handle.write("\n")


def main() -> int:
    try:
        city_input = input("Enter a city name (e.g. New York, London, Tokyo, Miami, Paris): ")
        city, latitude, longitude = resolve_city(city_input)
        weather = fetch_weather(latitude, longitude)

        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "city": city,
            "latitude": latitude,
            "longitude": longitude,
            "temperature_c": weather["temperature_c"],
            "wind_speed_kmh": weather["wind_speed_kmh"],
        }

        append_history(HISTORY_FILE, entry)

        print(f"\nWeather for {city}:")
        print(f"  Temperature : {entry['temperature_c']} °C")
        print(f"  Wind speed  : {entry['wind_speed_kmh']} km/h")
        print(f"\nLogged to {HISTORY_FILE.resolve()}")
        return 0

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    except requests.exceptions.Timeout:
        print("Error: The weather API request timed out. Please try again.", file=sys.stderr)
        return 1
    except requests.exceptions.ConnectionError:
        print(
            "Error: Unable to reach the weather API. Check your network connection.",
            file=sys.stderr,
        )
        return 1
    except requests.exceptions.HTTPError as exc:
        print(f"Error: Weather API returned an HTTP error: {exc}", file=sys.stderr)
        return 1
    except requests.exceptions.RequestException as exc:
        print(f"Error: Network request failed: {exc}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"Error: Could not write weather history: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
