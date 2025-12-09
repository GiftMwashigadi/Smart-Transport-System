import os
import requests
from django.conf import settings

def get_weather(latitude, longitude):
    """
    Get weather data from OpenWeatherMap API
    """
    api_key = settings.WEATHER_API_KEY
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={latitude}&lon={longitude}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        weather_conditions = {
            'Thunderstorm': 'Thunderstorm',
            'Drizzle': 'Drizzle',
            'Rain': 'Rain',
            'Snow': 'Snow',
            'Clear': 'Clear sky',
            'Clouds': 'Cloudy',
            'Mist': 'Mist',
            'Smoke': 'Smoke',
            'Haze': 'Haze',
            'Dust': 'Dust',
            'Fog': 'Fog',
            'Sand': 'Sand',
            'Ash': 'Ash',
            'Squall': 'Squall',
            'Tornado': 'Tornado'
        }
        
        weather_condition = weather_conditions.get(data['weather'][0]['main'], 'Unknown')
        
        return {
            'temperature': data['main']['temp'],
            'feels_like': data['main']['feels_like'],
            'humidity': data['main']['humidity'],
            'wind_speed': data['wind']['speed'] * 3.6,  # Convert m/s to km/h
            'weather_condition': weather_condition,
            'description': data['weather'][0]['description'].title(),
            'icon': data['weather'][0]['icon'],
            'city': data.get('name', 'Unknown Location')
        }
    except requests.RequestException as e:
        print(f"Error fetching weather data: {e}")
        return None

def get_weather_advice(weather_condition, temperature):
    """
    Get travel advice based on weather conditions
    """
    advice = []
    
    if temperature < 5:
        advice.append("❄️ It's very cold! Wear a heavy coat, hat, and gloves.")
    elif temperature < 15:
        advice.append("🥶 It's chilly. A jacket is recommended.")
    elif temperature > 30:
        advice.append("🥵 It's very hot! Stay hydrated and avoid direct sunlight.")
    elif temperature > 25:
        advice.append("☀️ It's hot outside. Wear light clothing and stay hydrated.")
    
    if weather_condition in ['Thunderstorm', 'Heavy Rain']:
        advice.append("⚡ Avoid outdoor activities. Seek shelter if you hear thunder.")
    elif weather_condition in ['Rain', 'Drizzle']:
        advice.append("☔ Bring an umbrella or raincoat. Roads may be slippery.")
    elif weather_condition == 'Snow':
        advice.append("❄️ Drive carefully. Roads may be icy and slippery.")
    elif weather_condition == 'Clear sky' and temperature > 20:
        advice.append("😎 Perfect weather for outdoor activities! Don't forget sunscreen.")
    
    return advice