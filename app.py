
from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib

app = Flask(__name__)
CORS(app)

# Load trained model and scaler
model = joblib.load("weather_model.pkl")
scaler = joblib.load("weather_scaler.pkl")

# Load monthly weather data
df = pd.read_csv(
    "dataset/processed/monthly_weather.csv"
)

features = [
    "avg_temperature",
    "max_temperature",
    "min_temperature",
    "total_rainfall",
    "rainy_days"
]

weather_labels = {
    0: "Rainy",
    1: "Cool",
    2: "Hot and Dry"
}

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    destination = data.get("destination")
    month = int(data.get("month"))

    selected = df[
        (df["Destination"] == destination) &
        (df["month"] == month)
    ]

    if selected.empty:
        return jsonify({
            "error": "No historical data found"
        }), 404

    # Calculate historical averages
    weather = selected[features].mean().to_frame().T

    # Predict weather category
    scaled = scaler.transform(weather)
    cluster = int(model.predict(scaled)[0])

    return jsonify({
        "destination": destination,
        "month": month,
        "avg_temperature": round(
            weather.iloc[0]["avg_temperature"], 2
        ),
        "max_temperature": round(
            weather.iloc[0]["max_temperature"], 2
        ),
        "min_temperature": round(
            weather.iloc[0]["min_temperature"], 2
        ),
        "total_rainfall": round(
            weather.iloc[0]["total_rainfall"], 2
        ),
        "rainy_days": round(
            weather.iloc[0]["rainy_days"], 2
        ),
        "weather_type": weather_labels[cluster]
    })


@app.route("/")
def home():
    return "CrowdCast API is running!"


if __name__ == "__main__":
    app.run(debug=True, port=5000)
