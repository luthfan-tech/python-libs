import matplotlib.pyplot as plt
import pandas as pd


# ============================================================
# Matplotlib Practice — Day 3
# ============================================================


# Load the CSV data
df = pd.read_csv("matplotlib_sales_data.csv")


# ============================================================
# Exercise 1 — Line Chart
# Daily Revenue
# ============================================================

daily = df.groupby("Date")["Revenue"].sum()

plt.figure(figsize=(10, 5))

plt.plot(
    daily.index,
    daily.values,
    label="Daily Revenue"
)

plt.title("Daily Revenue")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.legend()
plt.grid(True)

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
plt.close()


# ============================================================
# Exercise 2 — Bar Chart
# Revenue by Category
# ============================================================

category = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(8, 5))

plt.bar(
    category.index,
    category.values
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.grid(axis="y")

plt.tight_layout()

plt.show()
plt.close()


# ============================================================
# Exercise 3 — Scatter Plot
# Units vs Revenue
# ============================================================

plt.figure(figsize=(8, 5))

plt.scatter(
    df["Units"],
    df["Revenue"]
)

plt.title("Units vs Revenue")
plt.xlabel("Units")
plt.ylabel("Revenue")
plt.grid(True)

plt.tight_layout()

plt.show()
plt.close()


# ============================================================
# Exercise 4 — Histogram
# Revenue Distribution
# ============================================================

plt.figure(figsize=(8, 5))

plt.hist(
    df["Revenue"],
    bins=5
)

plt.title("Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.grid(axis="y")

plt.tight_layout()

plt.show()
plt.close()


# ============================================================
# Exercise 5 — Save Chart
# Revenue by Category
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    category.index,
    category.values
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.grid(axis="y")

plt.tight_layout()

plt.savefig(
    "revenue_by_category.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Chart successfully saved as revenue_by_category.png!")
