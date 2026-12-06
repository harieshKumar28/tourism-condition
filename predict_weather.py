
import joblib
import pandas as pd

# Load trained model and scaler
model = joblib.load("weather_model.pkl")
scaler = joblib.load("weather_scaler.pkl")

# Example weather input
weather_data = pd.DataFrame([{
    "avg_temperature": 28.0,
    "max_temperature": 35.0,
    "min_temperature": 22.0,
    "total_rainfall": 30.0,
    "rainy_days": 3
}])

# Scale input
weather_scaled = scaler.transform(weather_data)

# Predict cluster
cluster = model.predict(weather_scaled)[0]

# Convert cluster to readable label
weather_labels = {
    0: "Rainy",
    1: "Cool",
    2: "Hot and Dry"
}

print("PREDICTION RESULT")
print("-----------------")
print("Weather cluster:", cluster)
print("Weather type:", weather_labels[cluster])
