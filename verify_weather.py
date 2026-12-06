
import pandas as pd

df = pd.read_csv("dataset/processed/weather_daily.csv")

print("DATASET SHAPE:", df.shape)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated(subset=["Destination", "time"]).sum())

print("\nRECORDS PER DESTINATION:")
print(df.groupby("Destination").size())

print("\nDATE RANGE:")
print(df["time"].min(), "to", df["time"].max())

print("\nWEATHER SUMMARY:")
print(df[[
    "temperature_2m_mean",
    "precipitation_sum"
]].describe())
