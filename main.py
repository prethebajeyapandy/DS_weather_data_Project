import requests
import json
import pandas as pd
import matplotlib.pyplot as plt
import os

#set your api key and city
API_KEY = "c6dc7910cae44d3e358a042d55ac1ce3"
city_name = "Madurai"

#API url
url = f"https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"

#fetch data
response = requests.get(url)
# print("API raw response:", response.text)   # Debug line
#convert JSON
data = response.json()

#save to json file
with open("data/raw.json", "w") as file:
    json.dump(data, file, indent=4)


weather = {
    "City": data["name"],
    "Temperature": data["main"]["temp"],
    "Humidity": data["main"]["humidity"],
    "Pressure": data["main"]["pressure"],
    "Wind Speed": data["wind"]["speed"]
}

df = pd.DataFrame([weather])
print(df)

# Graph 1: Temperature, Humidity, Pressure, Wind Speed in one bar graph
labels = ['Temperature', 'Humidity', 'Pressure', 'Wind Speed']
values = [
    weather['Temperature'],
    weather['Humidity'],
    weather['Pressure'],
    weather['Wind Speed']
]

plt.figure(figsize=(8, 5))
plt.bar(labels, values)
plt.title(f"Weather Stats for {city_name}")
plt.xlabel("Parameter")
plt.ylabel("Values")
plt.grid(axis='y', linestyle='--', alpha= 0.5)
plt.savefig("output/weather_chart.png")
plt.show()

#Save data to CSV
csv_path = "output/weather_data.csv"

if not os.path.exists(csv_path):
    df.to_csv(csv_path, index=False)
else:
    df.to_csv(csv_path, mode='a', header=False, index=False)

print("Weather data saved to CSV file successfully!")
