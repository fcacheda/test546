import requests
import json
from datetime import datetime, timezone
import os

BASE_URL = "https://api.weatherapi.com/v1/current.json"
CITY = "Coruña"

# Obtener la API key de la variable de entorno
API_KEY = os.environ["WEATHER_API_KEY"]

# Parámetros de la petición HTTP
params = {
    "key": API_KEY,
    "q": CITY,
    "lang": "es"
}

# Realizar la petición HTTP
response = requests.get(BASE_URL, params=params, timeout=15)

# Lanza una excepción si la respuesta HTTP no es correcta
response.raise_for_status()

# Procesar la respuesta JSON
data = response.json()

# Generar el resultado
out = {
    "api": "WeatherAPI",
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "city": data["location"]["name"],
    "country": data["location"]["country"],
    "temperature": data["current"]["temp_c"],
    "feelslike": data["current"]["feelslike_c"],
    "humidity": data["current"]["humidity"],
    "condition": data["current"]["condition"]["text"],
    "icon": "https:" + data["current"]["condition"]["icon"],
    "wind_speed": data["current"]["wind_kph"],
    "last_updated": data["current"]["last_updated"]
}

# Imprimir el resultado en formato JSON
print(json.dumps(out, ensure_ascii=False, indent=2))
