
import pandas as pd

# Load daily weather dataset
df = pd.read_csv("dataset/processed/weather_daily.csv")

# Convert date column
df["time"] = pd.to_datetime(df["time"])

# Extract year and month
df["year"] = df["time"].dt.year
df["month"] = df["time"].dt.month

# Group by destination, year and month
monthly = df.groupby(
    ["Destination", "year", "month"]
).agg(
    avg_temperature=("temperature_2m_mean", "mean"),
    max_temperature=("temperature_2m_max", "max"),
    min_temperature=("temperature_2m_min", "min"),
    total_rainfall=("precipitation_sum", "sum"),
    rainy_days=("rain_sum", lambda x: (x > 0).sum()),
    avg_weather_code=("weather_code", "mean")
).reset_index()

# Save monthly dataset
monthly.to_csv(
    "dataset/processed/monthly_weather.csv",
    index=False
)

print("MONTHLY WEATHER DATA CREATED!")
print("Dataset shape:", monthly.shape)

print("\nFirst 10 records:")
print(monthly.head(10))

print("\nRecords per destination:")
print(monthly.groupby("Destination").size())
