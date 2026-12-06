
import pandas as pd
import requests
import os
import time

OUTPUT_PATH = "dataset/processed"
os.makedirs(OUTPUT_PATH, exist_ok=True)

# Coordinates of our five destinations
destinations = {
    "Ooty": (11.4064, 76.6932),
    "Kodaikanal": (10.2381, 77.4892),
    "Munnar": (10.0889, 77.0595),
    "Goa": (15.4909, 73.8278),
    "Jaipur": (26.9124, 75.7873)
}

BASE_URL = "https://archive-api.open-meteo.com/v1/archive"

all_data = []

for destination, coordinates in destinations.items():

    latitude, longitude = coordinates

    print(f"Collecting weather data for {destination}...")

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": "2015-01-01",
        "end_date": "2025-12-31",
        "daily": [
            "temperature_2m_max",
            "temperature_2m_min",
            "temperature_2m_mean",
            "precipitation_sum",
            "rain_sum",
            "weather_code"
        ],
        "timezone": "Asia/Kolkata"
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=60
    )

    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data["daily"])
    df.insert(0, "Destination", destination)

    all_data.append(df)

    print(f"{destination}: {len(df)} daily records collected")

    time.sleep(1)

# Combine all destinations
weather = pd.concat(all_data, ignore_index=True)

# Save combined dataset
output_file = f"{OUTPUT_PATH}/weather_daily.csv"
weather.to_csv(output_file, index=False)

print("\nWEATHER DATA COLLECTION COMPLETED!")
print("Total records:", len(weather))
print("Saved to:", output_file)

print("\nFirst 5 records:")
print(weather.head())
