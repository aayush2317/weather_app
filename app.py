import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=19.47&longitude=72.80&current_weather=true"

response = requests.get(url)

data = response.json()

current = data["current_weather"]

print("Temperature:", current["temperature"], "°C")
print("Wind Speed:", current["windspeed"], "km/h")
print("Wind Direction:", current["winddirection"], "°")