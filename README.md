# Weather App with OpenWeather API

## Project Description
This is a Python-based Weather App that displays real-time weather information for any city using the OpenWeather API.

## Features
- Displays city name.
- Shows temperature in Celsius.
- Displays humidity.
- Shows weather conditions.
- Displays wind speed.
- Provides a 5-day weather forecast.

## Technologies Used
- Python
- OpenWeather API
- Requests
- Python-dotenv

## Installation

Install the required libraries:

```bash
pip install requests python-dotenv
```

## API Key Setup

1. Create an account on OpenWeather.
2. Get your API key.
3. Create a `.env` file.
4. Add your API key:

```env
OPENWEATHER_KEY=your_api_key
```

## Run the Project

```bash
python weather_app.py
```

Enter a city name to view its weather information.

## Output
The application displays real-time weather details and a five-day forecast.

## Conclusion
This project helps us understand Python programming, API integration, JSON parsing, and error handling.
