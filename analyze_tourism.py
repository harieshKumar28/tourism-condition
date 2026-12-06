
import pandas as pd
import os

DATA_PATH = "dataset/raw"

# --------------------------------
# 1. STATE-WISE TOURISM ANALYSIS
# --------------------------------

states = pd.read_csv(
    os.path.join(DATA_PATH, "41_T4.1.2.csv"),
    skiprows=4
)
# Clean state names first
states["States/UTs"] = (
    states["States/UTs"]
    .str.replace(r"\s*\d+$", "", regex=True)
    .str.replace(r"\s*[®©]+$", "", regex=True)
    .str.strip()
)

states["States/UTs"] = states["States/UTs"].replace({
    "Telengana": "Telangana"
})
# Convert visitor counts into numeric values
states["Value"] = pd.to_numeric(
    states["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

# Select 2025 domestic tourist visits
state_data = states[
    states["Metric"] == "2025 - DTV (in numbers)"
].copy()

# Remove national total
state_data = state_data[
    state_data["States/UTs"] != "Total"
]

# Sort by visitor count
state_data = state_data.sort_values(
    by="Value",
    ascending=False
)

print("\n===== TOP 10 TOURIST STATES (2025) =====")
print(state_data[["States/UTs", "Value"]].head(10))


# --------------------------------
# 2. MONUMENT-WISE ANALYSIS
# --------------------------------

monuments = pd.read_csv(
    os.path.join(DATA_PATH, "44_T4.2.3.csv"),
    skiprows=4
)

monuments["Value"] = pd.to_numeric(
    monuments["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

# Select domestic visitors for 2024-25
monument_data = monuments[
    monuments["Metric"] == "2024-25 - Domestic"
].copy()

# Remove aggregate rows
monument_data = monument_data[
    ~monument_data["Circle"].isin(["Total", "Grand Total"])
]

monument_data = monument_data.sort_values(
    by="Value",
    ascending=False
)

print("\n===== TOP 10 MONUMENTS (2024-25) =====")
print(
    monument_data[
        ["Circle", "Monuments", "Value"]
    ].head(10)
)


# --------------------------------
# 3. NATIONAL TOURISM TREND
# --------------------------------

national = pd.read_csv(
    os.path.join(DATA_PATH, "40_T4.1.1.csv"),
    skiprows=4
)

national["Value"] = pd.to_numeric(
    national["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

domestic = national[
    national["Metric"] ==
    "Tourist Visits (in numbers) - Domestic"
].copy()

print("\n===== NATIONAL DOMESTIC TOURISM =====")
print(domestic[["Year", "Value"]].tail(10))

print("\nEDA COMPLETED!")


# Clean state names without modifying the original CSV

states["States/UTs"] = (
    states["States/UTs"]
    .str.replace(r"\s*\d+$", "", regex=True)
    .str.replace(r"\s*[®©]+$", "", regex=True)
    .str.strip()
)

# Correct known spelling variation
states["States/UTs"] = states["States/UTs"].replace({
    "Telengana": "Telangana"
})

print("\n===== CLEANED STATE NAMES =====")
print(sorted(states["States/UTs"].unique()))
