# Live Weather Checker

This program takes a city name, finds its coordinates and gets current weather information from the Open-Meteo API.

It does not need an API key.

## What it shows

- Current temperature
- Weather condition in words
- Feels-like temperature
- Relative humidity
- Wind speed

There is also an option to compare more than one city.

## How it works

The program first uses the Open-Meteo Geocoding API to find the latitude and longitude for the city. It then sends those coordinates to the Forecast API to get the current weather values.

## How to run

Python 3 is required. Install the `requests` package first:

Then run:

```bash
python weather_checker.py
```

An internet connection is needed because the program gets live data from the API.

## Sample output

The values below are an example. Weather values change, so the output on your computer may be different.

```text
Live Weather Checker
Weather data provided by Open-Meteo.

1. Check one city
2. Compare multiple cities
3. Exit
Choose an option: 1
Enter a city name: Mumbai

Weather for Mumbai, India
------------------------------
Condition: Partly cloudy
Temperature: 29.4 °C
Feels like: 34.1 °C
Humidity: 72%
Wind speed: 13.2 km/h

1. Check one city
2. Compare multiple cities
3. Exit
Choose an option: 3
Goodbye!
```

## Files

- `weather_checker.py` - main program.

## Note

The program handles unknown city names and common connection problems with a message instead of stopping with a traceback. It uses a 10-second timeout for API requests.

Weather information is provided by [Open-Meteo](https://open-meteo.com/).
