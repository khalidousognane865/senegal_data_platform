import json
import requests

CITY = {"name": "Dakar", "lat": 14.7167, "lon": -17.4677}


def get(url, params):
    r = requests.get(url, params=params, timeout=30)
    r.raise_for_status()
    return r.json()


weather = get(
    "https://archive-api.open-meteo.com/v1/archive",
    params={
        "latitude": CITY["lat"],
        "longitude": CITY["lon"],
        "start_date": "2024-01-01",
        "end_date": "2024-01-02",
        "hourly": "temperature_2m,precipitation",
        "wind_speed_unit": "ms",
        "timezone": "UTC",
    },
)
air = get(
    "https://air-quality-api.open-meteo.com/v1/air-quality",
    params={
        "latitude": CITY["lat"],
        "longitude": CITY["lon"],
        "start_date": "2024-01-01",
        "end_date": "2024-01-02",
        "hourly": "pm10,pm2_5",
        "timezone": "UTC",
    },
)

wb = get(
    "https://api.worldbank.org/v2/country/SN/indicator/SP.POP.TOTL",
    params={"format": "json", "per_page": 5},
)


for name, data in [("weather", weather), ("air", air), ("worldbank", wb)]:
    print("======================================", name)
    print(json.dumps(data, indent=2)[:1200])
