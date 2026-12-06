
import pandas as pd

# Load monthly weather data
df = pd.read_csv(
    "dataset/processed/monthly_weather.csv"
)

# Create calendar features
df["month_name"] = pd.to_datetime(
    df["month"].astype(str),
    format="%m"
).dt.month_name()

df["days_in_month"] = pd.to_datetime(
    df["year"].astype(str) + "-" +
    df["month"].astype(str) + "-01"
).dt.days_in_month

# Define seasons
def get_season(month):
    if month in [12, 1, 2]:
        return "Winter"
    elif month in [3, 4, 5]:
        return "Summer"
    elif month in [6, 7, 8, 9]:
        return "Monsoon"
    else:
        return "Post-Monsoon"

df["season"] = df["month"].apply(get_season)

# Save dataset
df.to_csv(
    "dataset/processed/crowdcast_features.csv",
    index=False
)

print("CALENDAR FEATURES CREATED!")
print("Dataset shape:", df.shape)

print("\nFirst 10 records:")
print(df.head(10))

print("\nSeason distribution:")
print(df["season"].value_counts())
