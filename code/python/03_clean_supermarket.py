from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_excel(ROOT / "data" / "raw" / "supermarket_raw.xlsx", header=2)

df = df.rename(columns={df.columns[0]: "province"})
df["province"] = df["province"].str.split().str.join(" ")
df["province"] = df["province"].replace({
    "Thua Thien - Hue": "Thua Thien-Hue",
    "TP. Ho Chi Minh": "Ho Chi Minh city"
})

years = ["2019", "2020", "2021", "2022", "2023", "2024"]

df = df[["province"] + years]

print("Ha Giang original data:")
print(df[df["province"] == "Ha Giang"])

exclude = [
    "WHOLE COUNTRY",
    "Red River Delta",
    "Northern midlands and moutain areas",
    "North Central and Central coastal areas",
    "Central Highlands",
    "South East",
    "Mekong River Delta",
    "Ha Giang"
]

df = df[~df["province"].isin(exclude)]

df = df.melt(
    id_vars="province",
    var_name="year",
    value_name="supermarket_count"
)

df["year"] = df["year"].astype(int)

df["supermarket_count"] = pd.to_numeric(
    df["supermarket_count"], errors="coerce"
)

df = df.sort_values(["province", "year"])

print("\nValidation Results:")

print("Shape:", df.shape)
print("Provinces:", df["province"].nunique())
print("Years:", df["year"].nunique())

print("Missing values:")
print(df.isna().sum())

print("Duplicate keys:",
      df.duplicated(["province", "year"]).sum())

print("Records per year:")
print(df.groupby("year").size())

print(df.head())

if (
    len(df) == 372
    and df["province"].nunique() == 62
    and df["year"].nunique() == 6
    and df.isna().sum().sum() == 0
    and df.duplicated(["province", "year"]).sum() == 0
):
    df.to_csv(ROOT / "data" / "clean" / "supermarket_clean.csv", index=False)
    print("Cleaning completed!")
else:
    print("Validation failed. CSV not exported.")
