# translation_challenge.py

import sqlite3
import pandas as pd

# -----------------------------
# Dataset
# -----------------------------

sales_data = [
    ("Widget A", "Electronics", 29.99, 150, "2025-Q1"),
    ("Widget B", "Electronics", 49.99, 89, "2025-Q1"),
    ("Gadget X", "Accessories", 15.99, 300, "2025-Q1"),
    ("Widget A", "Electronics", 29.99, 200, "2025-Q2"),
    ("Gadget Y", "Accessories", 22.99, 175, "2025-Q2"),
    ("Widget C", "Electronics", 79.99, 50, "2025-Q2"),
    ("Gadget X", "Accessories", 15.99, 280, "2025-Q2"),
    ("Widget B", "Electronics", 49.99, 120, "2025-Q3"),
]

# -----------------------------
# Create DataFrame
# -----------------------------

df = pd.DataFrame(
    sales_data,
    columns=["product", "category", "unit_price", "quantity", "quarter"]
)

# -----------------------------
# Create SQLite Database
# -----------------------------

conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE sales (
    product TEXT,
    category TEXT,
    unit_price REAL,
    quantity INTEGER,
    quarter TEXT
)
""")

cursor.executemany(
    "INSERT INTO sales VALUES (?, ?, ?, ?, ?)",
    sales_data
)

conn.commit()

# ==========================================================
# QUESTION 1
# What is the total revenue (price × quantity) per product?
# ==============================================================

print("\nQUESTION 1")
print("SQL Solution:")

sql_q1 = """
SELECT
    product,
    SUM(unit_price * quantity) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC
"""

for row in cursor.execute(sql_q1):
    print(row)

print("\nPandas Solution:")

pandas_q1 = (
    df.assign(revenue=df["unit_price"] * df["quantity"])
      .groupby("product")["revenue"]
      .sum()
      .sort_values(ascending=False)
)

print(pandas_q1)

# ==========================================================
# QUESTION 2
# Which quarter had the highest total quantity sold?
# ==============================================================

print("\nQUESTION 2")
print("SQL Solution:")

sql_q2 = """
SELECT
    quarter,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY quarter
ORDER BY total_quantity DESC
LIMIT 1
"""

for row in cursor.execute(sql_q2):
    print(row)

print("\nPandas Solution:")

pandas_q2 = (
    df.groupby("quarter")["quantity"]
      .sum()
      .sort_values(ascending=False)
      .head(1)
)

print(pandas_q2)

# ==========================================================
# QUESTION 3
# What is the average unit price per category?
# ==============================================================

print("\nQUESTION 3")
print("SQL Solution:")

sql_q3 = """
SELECT
    category,
    AVG(unit_price) AS average_price
FROM sales
GROUP BY category
"""

for row in cursor.execute(sql_q3):
    print(row)

print("\nPandas Solution:")

pandas_q3 = df.groupby("category")["unit_price"].mean()

print(pandas_q3)

# ==========================================================
# QUESTION 4
# Which products had total quantity over 200 across all quarters?
# ==============================================================

print("\nQUESTION 4")
print("SQL Solution:")

sql_q4 = """
SELECT
    product,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
HAVING SUM(quantity) > 200
"""

for row in cursor.execute(sql_q4):
    print(row)

print("\nPandas Solution:")

pandas_q4 = (
    df.groupby("product")["quantity"]
      .sum()
      .loc[lambda x: x > 200]
)

print(pandas_q4)

# ==========================================================
# BONUS
# Use pd.read_sql() with one of the SQL queries
# ==============================================================

print("\nBONUS")
print("SQL query loaded directly into a DataFrame:\n")

bonus_df = pd.read_sql(sql_q1, conn)

print(bonus_df)

conn.close()