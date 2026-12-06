
import pandas as pd
import os

# Dataset folder
DATA_PATH = "dataset/raw"

files = [
    "40_T4.1.1.csv",
    "41_T4.1.2.csv",
    "44_T4.2.3.csv"
]

for file in files:

    path = os.path.join(DATA_PATH, file)

    print("\n" + "=" * 60)
    print("DATASET:", file)
    print("=" * 60)

    # First four rows contain report headings and source information
    df = pd.read_csv(path, skiprows=4)

    print("\nShape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())
