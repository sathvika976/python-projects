
import requests
from datetime import datetime

# Enter your OpenWeather API key
API_KEY = "6684be5b01b9c804670df71cb72455bd"

BASE_URL = "https://api.openweathermap.org/data/2.5"


# Get current weather
def get_weather(city):
    url = BASE_URL + "/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n===== CURRENT WEATHER =====")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Weather:", data["weather"][0]["description"])
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    except requests.exceptions.HTTPError:
        print("Invalid city or API key. Check your details.")

    except requests.exceptions.RequestException as e:
        print("Connection error:", e)


# Get 5-day weather forecast
def get_forecast(city):
    url = BASE_URL + "/forecast"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n===== 5 DAY WEATHER FORECAST =====")

        for item in data["list"]:
            date = datetime.fromtimestamp(item["dt"])

            temperature = item["main"]["temp"]
            description = item["weather"][0]["description"]

            print("\nDate & Time:", date)
            print("Temperature:", temperature, "°C")
            print("Weather:", description)

    except requests.exceptions.RequestException as e:
        print("Forecast error:", e)


# Main program
while True:
    print("\n===== WEATHER APPLICATION =====")
    print("1. Current Weather")
    print("2. 5 Day Forecast")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        city = input("Enter city name: ")
        get_weather(city)

    elif choice == "2":
        city = input("Enter city name: ")
        get_forecast(city)

    elif choice == "3":
        print("Thank you for using Weather App!")
        break

    else:
        print("Invalid choice! Try again.")
