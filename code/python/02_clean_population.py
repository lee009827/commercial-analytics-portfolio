from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_excel(ROOT / "data" / "raw" / "population_raw.xlsx", header=None, skiprows=4)

df = df.iloc[:, [0, 2, 5, 8, 11, 14, 17]]

df.columns = [
    "province", "2019", "2020", "2021",
    "2022", "2023", "2024"
]

df["province"] = df["province"].str.split().str.join(" ")

exclude = [
    "WHOLE COUNTRY",
    "Red River Delta",
    "Northern midlands and mountain areas",
    "Northern Central area and Central coastal area",
    "Central Highlands",
    "South East",
    "Mekong River Delta"
]

df = df[~df["province"].isin(exclude)]

df = df.melt(
    id_vars="province",
    var_name="year",
    value_name="population_thousand"
)

df["year"] = df["year"].astype(int)

df["population_thousand"] = pd.to_numeric(
    df["population_thousand"], errors="coerce"
)

df = df.sort_values(["province", "year"])

print("Shape:", df.shape)
print("Provinces:", df["province"].nunique())
print("Years:", df["year"].nunique())
print("Missing values:")
print(df.isna().sum())
print("Duplicate keys:", df.duplicated(["province", "year"]).sum())
print("Records per year:")
print(df.groupby("year").size())
print(df.head())

if (
    len(df) == 378
    and df["province"].nunique() == 63
    and df["year"].nunique() == 6
    and df.isna().sum().sum() == 0
    and df.duplicated(["province", "year"]).sum() == 0
):
    df.to_csv(ROOT / "data" / "clean" / "population_clean.csv", index=False)
    print("Cleaning completed!")
else:
    print("Validation failed. CSV not exported.")
