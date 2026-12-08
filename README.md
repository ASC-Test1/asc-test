# Weather Logger

A simple Python utility that looks up the current temperature and wind speed for a supported city using the free [Open-Meteo](https://open-meteo.com/) API, then appends each result to a local JSON history file.

## Prerequisites

- Python 3.9 or newer
- `pip` (comes with most Python installations)
- An internet connection (required to call the Open-Meteo API)

Supported cities: **New York**, **London**, **Tokyo**, **Miami**, and **Paris**.

## Installation

1. Open a terminal and move into this project directory:

   ```bash
   cd /path/to/asc-test
   ```

2. Install the required dependency:

   ```bash
   pip install requests
   ```

   Or, if your environment uses `pip3`:

   ```bash
   pip3 install requests
   ```

## How to Run

From the project directory, run:

```bash
python weather_logger.py
```

Or:

```bash
python3 weather_logger.py
```

When prompted, type a city name and press Enter:

```text
Enter a city name (e.g. New York, London, Tokyo, Miami, Paris): Tokyo
```

The script prints the current conditions and appends a new entry to `weather_history.json`.

## Example Output File

`weather_history.json` is a JSON array. Each run appends one object with an ISO 8601 UTC timestamp:

```json
[
  {
    "timestamp": "2026-03-08T21:47:12.345678+00:00",
    "city": "Tokyo",
    "latitude": 35.6762,
    "longitude": 139.6503,
    "temperature_c": 11.2,
    "wind_speed_kmh": 8.4
  },
  {
    "timestamp": "2026-03-08T22:05:01.112233+00:00",
    "city": "London",
    "latitude": 51.5074,
    "longitude": -0.1278,
    "temperature_c": 7.5,
    "wind_speed_kmh": 14.1
  }
]
```
