
import pandas as pd
import os

DATA_PATH = "dataset/raw"
OUTPUT_PATH = "dataset/processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

# -----------------------------
# 1. CLEAN STATE DATA
# -----------------------------

states = pd.read_csv(
    f"{DATA_PATH}/41_T4.1.2.csv",
    skiprows=4
)

states["States/UTs"] = (
    states["States/UTs"]
    .str.replace(r"\s*\d+$", "", regex=True)
    .str.replace(r"\s*[®©]+$", "", regex=True)
    .str.strip()
)

states["States/UTs"] = states["States/UTs"].replace({
    "Telengana": "Telangana"
})

states["Value"] = pd.to_numeric(
    states["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

states = states.dropna(subset=["Value"])

states.to_csv(
    f"{OUTPUT_PATH}/clean_state_tourism.csv",
    index=False
)


# -----------------------------
# 2. CLEAN MONUMENT DATA
# -----------------------------

monuments = pd.read_csv(
    f"{DATA_PATH}/44_T4.2.3.csv",
    skiprows=4
)

monuments["Value"] = pd.to_numeric(
    monuments["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

monuments = monuments.dropna(subset=["Value"])

monuments.to_csv(
    f"{OUTPUT_PATH}/clean_monument_tourism.csv",
    index=False
)


# -----------------------------
# 3. CLEAN NATIONAL DATA
# -----------------------------

national = pd.read_csv(
    f"{DATA_PATH}/40_T4.1.1.csv",
    skiprows=4
)

national["Value"] = pd.to_numeric(
    national["Value"].astype(str).str.replace(",", ""),
    errors="coerce"
)

national = national.dropna(subset=["Value"])

national.to_csv(
    f"{OUTPUT_PATH}/clean_national_tourism.csv",
    index=False
)


print("DATASET PREPARATION COMPLETED!")

print("\nGenerated files:")

for file in os.listdir(OUTPUT_PATH):
    print("-", file)
