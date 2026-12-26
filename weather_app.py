import requests
import os
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    if not API_KEY:
        print("API key not found. Please check your .env file.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n========== WEATHER REPORT ==========")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")
        print("====================================")

        # Get 5-day forecast
        forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

        forecast_response = requests.get(
            forecast_url, params=params, timeout=10
        )
        forecast_response.raise_for_status()

        forecast_data = forecast_response.json()

        print("\n========== NEXT 5 FORECASTS ==========")

        for item in forecast_data["list"][:5]:
            print(
                item["dt_txt"],
                "|",
                item["main"]["temp"], "°C",
                "|",
                item["weather"][0]["description"]
            )

        print("======================================")

    except requests.exceptions.HTTPError:
        if response.status_code == 404:
            print("City not found. Please enter a valid city.")
        elif response.status_code == 401:
            print("Invalid or inactive API key. Please check your key.")
        else:
            print("Weather API error:", response.status_code)

    except requests.exceptions.RequestException:
        print("Network error. Please check your internet connection.")

    except (KeyError, ValueError):
        print("Unable to read weather data.")


print("===== LIVE WEATHER APPLICATION =====")

city = input("Enter city name: ")

get_weather(city)
