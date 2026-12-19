
import requests
import streamlit as st

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


@st.cache_data(ttl=1800)
def get_coordinates(place):
    response = requests.get(
        GEOCODING_URL,
        params={
            "name": place,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=20
    )
    response.raise_for_status()

    results = response.json().get("results", [])

    if not results:
        raise ValueError("Location not found. Try another village or city.")

    location = results[0]

    return {
        "name": location["name"],
        "country": location.get("country", ""),
        "latitude": location["latitude"],
        "longitude": location["longitude"]
    }


@st.cache_data(ttl=1800)
def get_weather(latitude, longitude):
    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "apparent_temperature",
                "precipitation",
                "wind_speed_10m"
            ],
            "hourly": [
                "temperature_2m",
                "precipitation",
                "relative_humidity_2m"
            ],
            "daily": [
                "temperature_2m_max",
                "temperature_2m_min",
                "precipitation_sum",
                "precipitation_probability_max"
            ],
            "forecast_days": 7,
            "timezone": "auto"
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()
