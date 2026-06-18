import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


def get_weather(city="Noida"):
    if not API_KEY:
        return "Weather API key is missing."

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=5)
        data = response.json()

        if str(data.get("cod")) != "200":
            return f"City '{city}' not found."

        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        wind_speed = data["wind"]["speed"]

        return (
            f"The current weather in {city} is {description}. "
            f"Temperature is {temp} degrees Celsius, "
            f"feels like {feels_like} degrees Celsius. "
            f"Humidity is {humidity} percent and "
            f"wind speed is {wind_speed} meters per second."
        )

    except Exception as e:
        return f"Weather error: {e}"