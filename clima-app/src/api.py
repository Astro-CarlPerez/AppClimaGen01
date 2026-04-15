"""
Módulo de acceso a APIs externas.

APIs utilizadas (gratuitas, sin API key):
  - Open-Meteo Geocoding: https://geocoding-api.open-meteo.com
  - Open-Meteo Forecast:  https://api.open-meteo.com
"""

import json
import urllib.request
import urllib.parse


def fetch_json(url: str) -> dict:
    """Realiza una petición GET y devuelve el JSON como dict."""
    req = urllib.request.Request(url, headers={"User-Agent": "ClimaApp/1.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode())


def geocode(city: str) -> dict | None:
    """
    Convierte el nombre de una ciudad en coordenadas geográficas.

    Returns:
        dict con keys: name, country, lat, lon, tz
        None si la ciudad no se encontró.
    """
    url = (
        "https://geocoding-api.open-meteo.com/v1/search"
        f"?name={urllib.parse.quote(city)}&count=1&language=es&format=json"
    )
    data = fetch_json(url)
    results = data.get("results")
    if not results:
        return None
    r = results[0]
    return {
        "name":    r.get("name", city),
        "country": r.get("country", ""),
        "lat":     r["latitude"],
        "lon":     r["longitude"],
        "tz":      r.get("timezone", "auto"),
    }


def get_weather(lat: float, lon: float, tz: str) -> dict:
    """
    Obtiene el clima actual y pronóstico de 7 días para las coordenadas dadas.

    Returns:
        dict con keys: current (dict) y daily (dict de listas).
    """
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,apparent_temperature,"
        "relative_humidity_2m,wind_speed_10m,weathercode,is_day"
        "&daily=weathercode,temperature_2m_max,temperature_2m_min,"
        "precipitation_sum,wind_speed_10m_max"
        f"&timezone={urllib.parse.quote(tz)}"
        "&forecast_days=7"
    )
    return fetch_json(url)
