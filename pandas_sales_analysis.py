import pandas as pd


# ============================================================
# Pandas Practice — Day 2
# ============================================================


# Exercise 1 — Load CSV

df = pd.read_csv("sales_data.csv")

print("Exercise 1:")
print(df)


# Exercise 2 — Inspect dataset

print("\nExercise 2:")
print("First 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)


# Exercise 3 — Dataset information

print("\nExercise 3:")
df.info()

print("\nDescriptive statistics:")
print(df.describe())


# Exercise 4 — Select columns

print("\nExercise 4:")
print(df[["Product", "Category", "Units"]])


# Exercise 5 — iloc

print("\nExercise 5:")

print("First 5 rows:")
print(df.iloc[:5])

print("\nFirst 3 columns:")
print(df.iloc[:, :3])

print("\nSecond row:")
print(df.iloc[1])


# Exercise 6 — loc

print("\nExercise 6:")
electronics = df.loc[df["Category"] == "Electronics"]
print(electronics)


# Exercise 7 — Filtering

print("\nExercise 7:")
high_records = df[df["Units"] > 4]
print(high_records)


# Exercise 8 — Multiple conditions

print("\nExercise 8:")
result = df[
    (df["Category"] == "Audio") &
    (df["City"] == "Bangalore")
]
print(result)


# Exercise 9 — Missing values

print("\nExercise 9:")
print(df.isnull().sum())


# Exercise 10 — Fill missing values

df["Units"] = df["Units"].fillna(0)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].mean()
)

print("\nExercise 10:")
print("Missing values after cleaning:")
print(df.isnull().sum())


# Exercise 11 — Create Revenue

df["Revenue"] = df["Units"] * df["Unit_Price"]

print("\nExercise 11:")
print(df.head())


# Exercise 12 — Sort by Revenue

df = df.sort_values(
    by="Revenue",
    ascending=False
)

print("\nExercise 12:")
print(df.head())


# Exercise 13 — Total Revenue

total_revenue = df["Revenue"].sum()

print("\nExercise 13:")
print(f"Total Revenue: ${total_revenue:,.2f}")


# Exercise 14 — Group by Category

category_summary = (
    df.groupby("Category")["Revenue"]
    .agg(["sum", "mean"])
)

category_summary.columns = [
    "Total_Revenue",
    "Average_Revenue"
]

print("\nExercise 14:")
print(category_summary)


# Exercise 15 — Group by City

city_revenue = (
    df.groupby("City")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\nExercise 15:")
print(city_revenue)