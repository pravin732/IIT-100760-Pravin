import requests
import os
import json
from dotenv import load_dotenv
load_dotenv()
try:
    url = "https://api.openweathermap.org/data/2.5/weather"
    api_key = os.getenv("Openweather_key")
    city = input("Enter city Name: ")
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    resp = requests.get(url, params)
    resp.raise_for_status()
    result = resp.json()
    print(json.dumps(result, indent=2))
except Exception as err:
    print("ERROR:", err)
