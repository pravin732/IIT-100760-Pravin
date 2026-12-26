import os
from langchain.chat_models import init_chat_model
import requests
from dotenv import load_dotenv
load_dotenv()
def get_weather(city):
    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_API_KEY"),
        "units": "metric"
    }
    try:
        resp = requests.get(WEATHER_URL, weather_params)
        resp.raise_for_status()
        return resp.text
    except Exception as err:
        return "ERROR: " + str(err)

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(LLM, api_key=os.getenv("GROQ_API_KEY"))

city = input("Enter city: ")
weather = get_weather(city)
question = input("Ask anything related to weather: ")
prompt = f"""
You are helpful assistant.
Answer the user question based on given weather details.
If weather reports error, mention accordingly.

City: {city}
Current Weather: {weather}
User Question: {question}
"""
answer = llm.invoke(prompt)
print("Answer:", answer.content)