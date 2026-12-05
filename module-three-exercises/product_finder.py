import sqlite3

# Create database in memory
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE products (
    name TEXT,
    category TEXT,
    price REAL,
    rating REAL,
    in_stock INTEGER
)
""")

# Insert sample data
products = [
    ("Wireless Mouse", "Accessories", 29.99, 4.5, 1),
    ("Mechanical Keyboard", "Accessories", 89.99, 4.8, 1),
    ("USB-C Hub", "Accessories", 34.99, 4.2, 0),
    ("27-inch Monitor", "Displays", 299.99, 4.6, 1),
    ("24-inch Monitor", "Displays", 179.99, 4.3, 1),
    ("Webcam HD", "Accessories", 49.99, 3.9, 1),
    ("Noise-Canceling Headphones", "Audio", 199.99, 4.7, 1),
    ("Bluetooth Speaker", "Audio", 59.99, 4.1, 0),
    ("Laptop Stand", "Accessories", 39.99, 4.4, 1),
    ("External SSD 1TB", "Storage", 89.99, 4.6, 1),
    ("External SSD 2TB", "Storage", 149.99, 4.5, 1),
    ("Flash Drive 64GB", "Storage", 12.99, 4.0, 1),
]

cursor.executemany(
    "INSERT INTO products VALUES (?, ?, ?, ?, ?)",
    products
)

# --------------------------------------------------
# 1. Which products are out of stock?
# --------------------------------------------------
print("\n1. Products Out of Stock")
print("-" * 30)

cursor.execute("""
SELECT name, category
FROM products
WHERE in_stock = 0
""")

for row in cursor.fetchall():
    print(row)

# --------------------------------------------------
# 2. Rating >= 4.5 and price < $100
# --------------------------------------------------
print("\n2. Highly Rated Products Under $100")
print("-" * 30)

cursor.execute("""
SELECT name, rating, price
FROM products
WHERE rating >= 4.5
AND price < 100
""")

for row in cursor.fetchall():
    print(row)

# --------------------------------------------------
# 3. 3 Most Expensive Accessories
# --------------------------------------------------
print("\n3. Top 3 Most Expensive Accessories")
print("-" * 30)

cursor.execute("""
SELECT name, price
FROM products
WHERE category = 'Accessories'
ORDER BY price DESC
LIMIT 3
""")

for row in cursor.fetchall():
    print(row)

# --------------------------------------------------
# 4. Products with 'Monitor' in the name
# --------------------------------------------------
print("\n4. Products Containing 'Monitor'")
print("-" * 30)

cursor.execute("""
SELECT *
FROM products
WHERE name LIKE '%Monitor%'
""")

for row in cursor.fetchall():
    print(row)

# --------------------------------------------------
# 5. Non-Accessories in stock
# --------------------------------------------------
print("\n5. In-Stock Products Not in Accessories")
print("-" * 30)

cursor.execute("""
SELECT name, category, price
FROM products
WHERE category != 'Accessories'
AND in_stock = 1
ORDER BY category, price
""")

for row in cursor.fetchall():
    print(row)

# Close connection
conn.close()