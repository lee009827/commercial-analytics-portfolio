from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

retail = pd.read_csv(ROOT / "data" / "clean" / "retail_sales_clean.csv")
population = pd.read_csv(ROOT / "data" / "clean" / "population_clean.csv")
supermarket = pd.read_csv(ROOT / "data" / "clean" / "supermarket_clean.csv")

print("Retail rows:", len(retail))
print("Population rows:", len(population))
print("Supermarket rows:", len(supermarket))

print("\nDuplicate keys:")

print("Retail:",
      retail.duplicated(["province", "year"]).sum())

print("Population:",
      population.duplicated(["province", "year"]).sum())

print("Supermarket:",
      supermarket.duplicated(["province", "year"]).sum())

check1 = retail[["province", "year"]].merge(
    population[["province", "year"]],
    on=["province", "year"],
    how="outer",
    indicator=True
)

print("\nRetail vs Population:")
print(check1["_merge"].value_counts())

check2 = retail[["province", "year"]].merge(
    supermarket[["province", "year"]],
    on=["province", "year"],
    how="left",
    indicator=True
)

print("\nRetail vs Supermarket:")
print(check2["_merge"].value_counts())

missing = check2[check2["_merge"] == "left_only"]

print("\nProvinces without supermarket data:")
print(missing["province"].unique())
