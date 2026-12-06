
import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load prepared dataset
df = pd.read_csv(
    "dataset/processed/crowdcast_features.csv"
)

# Select numerical weather features
features = [
    "avg_temperature",
    "max_temperature",
    "min_temperature",
    "total_rainfall",
    "rainy_days"
]

X = df[features]

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train K-Means model with 3 clusters
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["weather_cluster"] = model.fit_predict(X_scaled)
# Assign readable weather labels
weather_labels = {
    0: "Rainy",
    1: "Cool",
    2: "Hot and Dry"
}

df["weather_type"] = df["weather_cluster"].map(
    weather_labels
)

# Save trained model and scaler
joblib.dump(model, "weather_model.pkl")
joblib.dump(scaler, "weather_scaler.pkl")

# Save clustered dataset
df.to_csv(
    "dataset/processed/weather_clusters.csv",
    index=False
)

print("MODEL TRAINING COMPLETED!")

print("\nCluster distribution:")
print(df["weather_cluster"].value_counts())


print("\nCluster characteristics:")
print(
    df.groupby("weather_cluster")[features].mean().round(2)
)

print("\nSaved:")
print("- weather_model.pkl")
print("- weather_scaler.pkl")
print("- weather_clusters.csv")
print("\nWeather type distribution:")
print(df["weather_type"].value_counts())