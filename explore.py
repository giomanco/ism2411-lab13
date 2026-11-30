"""
Self Relfection Questions:
1. A boolean filter creates a True/False check for each row based on a condition and uses that  to keep only the rows where the condition equals to True.

2. df["revenue"] returns a 1D pandas Series, whereas df[["revenue"]] returns a 2D DataFrame. This matters when a method or operation expects a DataFrame versus Series-specific behavior.

3. Pandas automates repeatable multi-step workflows in code, handles larger datasets reliably without manual clicking, and makes every filter, calculation, and export reproducible and easy to audit.
"""

import pandas as pd

# Exercise 1: 
df = pd.read_csv("data/retail_sales.csv")
print("=== Exercise 1: head, shape, columns, dtypes ===")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Dtypes:\n", df.dtypes)

# Exercise 2: 
south = df[df["region"] == "South"]
print("\n=== Exercise 2: South rows count and head ===")
print("South count:", len(south))
print(south.head())

# Exercise 3:
top5_revenue = df.sort_values("revenue", ascending=False).head(5)
print("\n=== Exercise 3: Top 5 by revenue ===")
print(top5_revenue)

# Exercise 4:
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print("\n=== Exercise 4: Big South count and head ===")
print("Big South count:", len(big_south))
print(big_south.head())

# Exercise 5:
df["per_unit"] = df["revenue"] / df["quantity"]
print("\n=== Exercise 5: New per_unit column and mean ===")
print(df.head())
print("Mean per-unit price:", df["per_unit"].mean())

# Exercise 6: 
print("\n=== Exercise 6: Region unique values and value counts ===")
print("Unique regions:", df["region"].unique())
print("Region value counts:\n", df["region"].value_counts())

# Exercise 7:
subset_df = df[["region", "product", "revenue"]]
print("\n=== Exercise 7: Subset DataFrame shape ===")
print("Subset shape:", subset_df.shape)

# Exercise 8: Save
df.to_csv("data/explored.csv", index=False)
print("\n=== Exercise 8: Saved data/explored.csv ===")
