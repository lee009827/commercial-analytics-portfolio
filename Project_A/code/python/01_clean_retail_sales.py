from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_excel(ROOT / "data" / "raw" / "retail_sales_raw.xlsx", header=2)

df = df.rename(columns={df.columns[0]: "province"})
df["province"] = df["province"].str.split().str.join(" ")

years = ["2019", "2020", "2021", "2022", "2023", "2024"]
df = df[["province"] + years]

exclude = [
    "WHOLE COUNTRY",
    "Red River Delta",
    "Northern midlands and mountain areas",
    "North Central and Central coastal areas",
    "Central Highlands",
    "South East",
    "Mekong River Delta",
    "Ha Tay"
]

df = df[~df["province"].isin(exclude)]

df = df.melt(
    id_vars="province",
    var_name="year",
    value_name="retail_sales"
)

df["year"] = df["year"].astype(int)
df["retail_sales"] = pd.to_numeric(
    df["retail_sales"], errors="coerce"
)

print(df.shape)
print(df.isna().sum())
print(df.duplicated(["province", "year"]).sum())
print(df.head())

if len(df) == 378 and df.isna().sum().sum() == 0 and df.duplicated(["province", "year"]).sum() == 0:
    df.to_csv(ROOT / "data" / "clean" / "retail_sales_clean.csv", index=False)
    print("Cleaning completed!")
else:
    print("Validation failed. CSV not exported.")
