import requests
import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

os.makedirs("reports", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

city = input("Enter City Name: ")

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

try:
    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code != 200:
        print("Error:", data.get("message"))
        exit()

    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    weather = data["weather"][0]["main"]
    wind_speed = data["wind"]["speed"]

    print("\n===== WEATHER REPORT =====")
    print(f"City: {city}")
    print(f"Temperature: {temperature} °C")
    print(f"Humidity: {humidity}%")
    print(f"Weather Condition: {weather}")
    print(f"Wind Speed: {wind_speed} m/s")

    alerts = []

    if temperature > 35:
        alerts.append("High Temperature Alert")

    if humidity > 85:
        alerts.append("High Humidity Alert")

    if weather.lower() == "rain":
        alerts.append("Rain Alert")

    print("\n===== ALERT STATUS =====")

    if alerts:
        for a in alerts:
            print(a)
    else:
        print("No Weather Alerts")

    df = pd.DataFrame({
        "Date": [datetime.now()],
        "City": [city],
        "Temperature": [temperature],
        "Humidity": [humidity],
        "Weather": [weather],
        "Wind Speed": [wind_speed],
        "Alerts": [", ".join(alerts) if alerts else "No Alerts"]
    })

    csv_file = f"reports/weather_report_{city}.csv"
    df.to_csv(csv_file, index=False)

    print(f"\nCSV Report Saved: {csv_file}")

    weather_data = {
        "Temperature": temperature,
        "Humidity": humidity,
        "Wind Speed": wind_speed
    }

    plt.figure(figsize=(7, 5))
    plt.bar(weather_data.keys(), weather_data.values())

    plt.title(f"Weather Analysis - {city}")

    chart_file = f"outputs/weather_chart_{city}.png"
    plt.savefig(chart_file, dpi=300, bbox_inches="tight")

    print(f"Chart Saved: {chart_file}")

    plt.show()

except Exception as e:
    print("Error:", e)