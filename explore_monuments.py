
import pandas as pd

df = pd.read_csv(
    "dataset/processed/clean_monument_tourism.csv"
)

df["Monuments"] = df["Monuments"].astype(str)

keywords = [
    "Ooty",
    "Udhagamandalam",
    "Kodaikanal",
    "Munnar",
    "Goa",
    "Jaipur",
    "Rajasthan"
]

print("MONUMENT MATCHES\n")

for keyword in keywords:
    matches = df[
        df["Monuments"].str.contains(
            keyword,
            case=False,
            na=False
        )
        |
        df["Circle"].str.contains(
            keyword,
            case=False,
            na=False
        )
    ]

    print(f"\n--- {keyword} ---")

    if matches.empty:
        print("No matching records found")
    else:
        print(matches.to_string(index=False))
