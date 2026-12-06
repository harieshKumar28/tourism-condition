
import pandas as pd
import joblib

# Load datasets and trained model
df = pd.read_csv(
    "dataset/processed/monthly_weather.csv"
)

model = joblib.load("weather_model.pkl")
scaler = joblib.load("weather_scaler.pkl")

# Weather features
features = [
    "avg_temperature",
    "max_temperature",
    "min_temperature",
    "total_rainfall",
    "rainy_days"
]

# Available destinations
destinations = [
    "Ooty",
    "Kodaikanal",
    "Munnar",
    "Goa",
    "Jaipur"
]

print("===== CROWDCAST WEATHER ANALYSIS =====")

print("\nAvailable destinations:")
for i, destination in enumerate(destinations, 1):
    print(f"{i}. {destination}")

choice = int(input("\nSelect destination (1-5): "))
destination = destinations[choice - 1]

month = int(input("Enter month (1-12): "))

if month < 1 or month > 12:
    raise ValueError("Month must be between 1 and 12")

# Get historical records for selected destination and month
selected = df[
    (df["Destination"] == destination) &
    (df["month"] == month)
]

if selected.empty:
    print("No historical records found.")
    raise SystemExit

# Calculate historical monthly averages
weather = selected[features].mean().to_frame().T

# Predict weather cluster
weather_scaled = scaler.transform(weather)
cluster = int(model.predict(weather_scaled)[0])

weather_labels = {
    0: "Rainy",
    1: "Cool",
    2: "Hot and Dry"
}

print("\n===== PREDICTION RESULT =====")
print("Destination:", destination)
print("Selected month:", month)
print("Historical period: 2015-2025")

print("\nAverage historical weather:")
print(weather.round(2).to_string(index=False))

print("\nPredicted weather type:",
      weather_labels[cluster])
