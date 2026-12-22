import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_json_data(url, parameters):
    try:
        response = requests.get(url, params=parameters, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.Timeout:
        print("The request took too long. Please try again.")
    except requests.exceptions.RequestException:
        print("Could not connect to the weather service. Check your internet connection.")
    except ValueError:
        print("The service returned data that could not be read.")

    return None


def get_city_coordinates(city_name):
    parameters = {
        "name": city_name,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    data = get_json_data(GEOCODING_URL, parameters)
    if data is None:
        return None

    results = data.get("results")
    if not results:
        print(f"Could not find '{city_name}'. Try another city name.")
        return None

    return results[0]


def get_weather_data(latitude, longitude):
    parameters = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,relative_humidity_2m,apparent_temperature,"
            "weather_code,wind_speed_10m"
        ),
        "temperature_unit": "celsius",
        "wind_speed_unit": "kmh",
        "timezone": "auto"
    }

    return get_json_data(WEATHER_URL, parameters)


def describe_weather(code):
    weather_descriptions = {
        0: "Clear sky",
        1: "Mainly clear",
        2: "Partly cloudy",
        3: "Overcast",
        45: "Fog",
        48: "Depositing rime fog",
        51: "Light drizzle",
        53: "Moderate drizzle",
        55: "Dense drizzle",
        56: "Light freezing drizzle",
        57: "Dense freezing drizzle",
        61: "Slight rain",
        63: "Moderate rain",
        65: "Heavy rain",
        66: "Light freezing rain",
        67: "Heavy freezing rain",
        71: "Slight snowfall",
        73: "Moderate snowfall",
        75: "Heavy snowfall",
        77: "Snow grains",
        80: "Slight rain showers",
        81: "Moderate rain showers",
        82: "Violent rain showers",
        85: "Slight snow showers",
        86: "Heavy snow showers",
        95: "Thunderstorm",
        96: "Thunderstorm with hail",
        99: "Thunderstorm with heavy hail"
    }

    return weather_descriptions.get(code, "Weather conditions unavailable")


def get_city_weather(city_name):
    location = get_city_coordinates(city_name)
    if location is None:
        return None

    weather_data = get_weather_data(
        location["latitude"],
        location["longitude"]
    )
    if weather_data is None:
        return None

    current = weather_data.get("current")
    if not current:
        print("Current weather data was not available for this city.")
        return None

    return {
        "name": location.get("name", city_name),
        "country": location.get("country", ""),
        "temperature": current.get("temperature_2m"),
        "feels_like": current.get("apparent_temperature"),
        "humidity": current.get("relative_humidity_2m"),
        "wind_speed": current.get("wind_speed_10m"),
        "description": describe_weather(current.get("weather_code"))
    }


def show_weather(weather):
    place = weather["name"]
    if weather["country"]:
        place += ", " + weather["country"]

    print(f"\nWeather for {place}")
    print("------------------------------")
    print(f"Condition: {weather['description']}")
    print(f"Temperature: {weather['temperature']} °C")
    print(f"Feels like: {weather['feels_like']} °C")
    print(f"Humidity: {weather['humidity']}%")
    print(f"Wind speed: {weather['wind_speed']} km/h")


def check_one_city():
    city = input("Enter a city name: ").strip()
    if not city:
        print("City name cannot be empty.")
        return

    weather = get_city_weather(city)
    if weather is not None:
        show_weather(weather)


def compare_cities():
    city_input = input("Enter city names separated by commas: ").strip()
    cities = [city.strip() for city in city_input.split(",") if city.strip()]

    if len(cities) < 2:
        print("Please enter at least two city names.")
        return

    print("\nWeather comparison")
    for city in cities:
        weather = get_city_weather(city)
        if weather is not None:
            show_weather(weather)



print("Live Weather Checker")
print("Weather data provided by Open-Meteo.")

while True:
    print("\n1. Check one city")
    print("2. Compare multiple cities")
    print("3. Exit")

    choice = input("Choose an option: ").strip()
    if choice == "1":
        check_one_city()
    elif choice == "2":
        compare_cities()
    elif choice == "3":
        print("Goodbye!")
        break
    else:
        print("Please choose 1, 2 or 3.")


