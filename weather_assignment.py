import json
import requests
url = "https://wttr.in/Dhaka?format=j1"
response = requests.get(url)
data = json.loads(response.text)
city = "Dhaka"
current = data["current_condition"][0]
temperature = current["temp_C"]
weather_desc = current["weatherDesc"][0]["value"]
humidity = current["humidity"]
wind_speed = current["windspeedKmph"]
print("Weather Information\n")
print(f"City: {city}")
print(f"Temperature: {temperature}°C")
print(f"Weather: {weather_desc}")
print(f"Humidity: {humidity}%")
print(f"Wind Speed: {wind_speed} km/h")