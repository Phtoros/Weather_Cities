import json
import csv
import requests
from statistics import mean
from datetime import datetime

print('Выберите формат файла: "json" или "csv"')
filename = input()

if filename == "json":
    with open("city.json", "r", encoding="utf-8") as file:
        data = json.load(file)
        cities = data["cities"]
elif filename == "csv":
    with open("city.csv", "r", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader)
        cities = [row[0] for row in reader]
else:
    print("Выбран неправильный формат файла!")
    exit()

YANDEX_GEOCODER_KEY = "7e94f818-0a35-412b-a3f1-3129ed91147d"
YANDEX_WEATHER_KEY = "33d3e57e-b850-48db-a138-558e4f5b40a2"

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
output_file = f"погода_{timestamp}.txt"

log_file = open(output_file, "w", encoding="utf-8")

print(f"Формат: {filename}", file=log_file)
print(f'Время: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}', file=log_file)
print(file=log_file)

temps = []
humidities = []
winds = []

print("\n=== ПОГОДА ДЛЯ ГОРОДОВ ===")
print("\n=== ПОГОДА ДЛЯ ГОРОДОВ ===", file=log_file)

for city in cities:
    print(f"\n {city}:")
    print(f"\n {city}:", file=log_file)

    geocode_url = "https://geocode-maps.yandex.ru/1.x/"
    geocode_params = {
        "apikey": YANDEX_GEOCODER_KEY,
        "geocode": f"{city},Россия",
        "format": "json",
        "results": 1,
    }

    try:
        geocode_response = requests.get(geocode_url, params=geocode_params)
        geocode_data = geocode_response.json()

        features = geocode_data["response"]["GeoObjectCollection"]["featureMember"]
        point = features[0]["GeoObject"]["Point"]["pos"]
        lon, lat = point.split()

        weather_url = "https://api.weather.yandex.ru/v2/forecast"
        weather_params = {"lat": lat, "lon": lon, "lang": "ru_RU"}
        headers = {"X-Yandex-Weather-Key": YANDEX_WEATHER_KEY}

        weather_response = requests.get(
            weather_url, params=weather_params, headers=headers
        )
        weather_data = weather_response.json()["fact"]

        temp = weather_data["temp"]
        humidity = weather_data["humidity"]
        wind = weather_data["wind_speed"]

        temps.append(temp)
        humidities.append(humidity)
        winds.append(wind)

        print(f"Температура: {temp}°C")
        print(f"Температура: {temp}°C", file=log_file)
        print(f"Влажность: {humidity}%")
        print(f"Влажность: {humidity}%", file=log_file)
        print(f"Ветер: {wind} м/с")
        print(f"Ветер: {wind} м/с", file=log_file)
        print(f" {weather_data['condition']}")
        print(f" {weather_data['condition']}", file=log_file)

    except Exception as e:
        print(f" {e}")
        print(f" {e}", file=log_file)

    print("-" * 30)
    print("-" * 30, file=log_file)

if temps:
    print("\n" + "=" * 50)
    print("СТАТИСТИКА ПО ВСЕМ ГОРОДАМ", file=log_file)
    print("=" * 50, file=log_file)

    print(f"\n ТЕМПЕРАТУРА:")
    print(f" ТЕМПЕРАТУРА:", file=log_file)
    print(f"   Средняя: {mean(temps):.1f}°C")
    print(f"   Средняя: {mean(temps):.1f}°C", file=log_file)
    print(f"   Максимум: {max(temps)}°C")
    print(f"   Максимум: {max(temps)}°C", file=log_file)
    print(f"   Минимум:  {min(temps)}°C")
    print(f"   Минимум:  {min(temps)}°C", file=log_file)

    print(f"\n ВЛАЖНОСТЬ:")
    print(f" ВЛАЖНОСТЬ:", file=log_file)
    print(f"   Средняя: {mean(humidities):.1f}%")
    print(f"   Средняя: {mean(humidities):.1f}%", file=log_file)
    print(f"   Максимум: {max(humidities)}%")
    print(f"   Максимум: {max(humidities)}%", file=log_file)
    print(f"   Минимум:  {min(humidities)}%")
    print(f"   Минимум:  {min(humidities)}%", file=log_file)

    print(f"\n ВЕТЕР:")
    print(f" ВЕТЕР:", file=log_file)
    print(f"   Средняя: {mean(winds):.1f} м/с")
    print(f"   Средняя: {mean(winds):.1f} м/с", file=log_file)
    print(f"   Максимум: {max(winds)} м/с")
    print(f"   Максимум: {max(winds)} м/с", file=log_file)
    print(f"   Минимум:  {min(winds)} м/с")
    print(f"   Минимум:  {min(winds)} м/с", file=log_file)

    print("\n" + "=" * 50)
    print("\n" + "=" * 50, file=log_file)

log_file.close()

print(f"\n Данные сохранены в файл: {output_file}")
