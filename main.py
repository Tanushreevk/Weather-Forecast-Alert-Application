import matplotlib.pyplot as plt
import requests
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime
import os

# Load environment variables
load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# User input
city = input("Enter City Name: ")

# API parameters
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

    else:
        # Weather data
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        weather = data["weather"][0]["main"]
        wind_speed = data["wind"]["speed"]

        # Display weather report
        print("\n===== WEATHER REPORT =====")
        print(f"City: {city}")
        print(f"Temperature: {temperature} °C")
        print(f"Humidity: {humidity}%")
        print(f"Weather Condition: {weather}")
        print(f"Wind Speed: {wind_speed} m/s")

        # Alert system
        alerts = []

        if temperature > 35:
            alerts.append("High Temperature Alert")

        if humidity > 85:
            alerts.append("High Humidity Alert")

        if weather.lower() == "rain":
            alerts.append("Rain Alert")

        if weather.lower() == "thunderstorm":
            alerts.append("Thunderstorm Alert")

        print("\n===== ALERT STATUS =====")

        if alerts:
            for alert in alerts:
                print(alert)
        else:
            print("No Weather Alerts")

        # Create report data
        report_data = {
            "Date": [datetime.now()],
            "City": [city],
            "Temperature": [temperature],
            "Humidity": [humidity],
            "Weather": [weather],
            "Wind Speed": [wind_speed],
            "Alerts": [", ".join(alerts) if alerts else "No Alerts"]
        }

        # Convert to DataFrame
        df = pd.DataFrame(report_data)

        # Save CSV report
        filename = f"reports/weather_report_{city}.csv"

        df.to_csv(filename, index=False)

        print(f"\nCSV Report Saved: {filename}")

        # Weather Visualization
        weather_data = {
            "Temperature": temperature,
            "Humidity": humidity,
            "Wind Speed": wind_speed
        }

        plt.figure(figsize=(6, 4))

        plt.bar(weather_data.keys(), weather_data.values())

        plt.title(f"Weather Analysis - {city}")

        chart_file = f"outputs/weather_chart_{city}.png"

        plt.savefig(chart_file)

        print(f"Chart Saved: {chart_file}")

        plt.show()        

except Exception as e:
    print("Error:", e)