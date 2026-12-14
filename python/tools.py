"""Two real tools. A tool is a normal Python function.

The text in quotes is for the AI: it reads it to decide when to use the tool.
"""
import requests


def get_weather(city: str) -> str:
    """Get the weather now in a city. Write the city name in English."""
    place = requests.get(
        "https://geocoding-api.open-meteo.com/v1/search",
        params={"name": city, "count": 1}, timeout=15,
    ).json().get("results")
    if not place:
        return f"I cannot find the city {city}."
    now = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": place[0]["latitude"], "longitude": place[0]["longitude"],
            "current": "temperature_2m,wind_speed_10m,precipitation",
        }, timeout=15,
    ).json()["current"]
    return (f"{place[0]['name']}, {place[0].get('country', '')}: {now['temperature_2m']} °C, "
            f"wind {now['wind_speed_10m']} km/h, rain {now['precipitation']} mm")


def get_rate(currency: str) -> str:
    """Get today's official rate of a currency in Georgian lari. Example: USD, EUR."""
    data = requests.get(
        "https://nbg.gov.ge/gw/api/ct/monetarypolicy/currencies/en/json/",
        params={"currencies": currency.upper()}, timeout=15,
    ).json()
    if not data or not data[0]["currencies"]:
        return f"I cannot find the currency {currency}."
    c = data[0]["currencies"][0]
    return f"{c['quantity']} {c['code']} = {c['rate']} GEL ({data[0]['date'][:10]})"
