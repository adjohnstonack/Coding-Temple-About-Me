import sqlite3

connection = sqlite3.connect("bookstore.db")
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")
 
cursor.execute("""
    CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    price REAL NOT NULL,
    in_stock INTEGER DEFAULT 1
 )
""")

books = [
    ("Dune", "Frank Herbert", 15.99, 1),
    ("Necromancer", "William Gibson", 12.99, 1),
    ("Snow Crash", "Neal Stephenson", 14.99, 1),
    ("The Left Hand of Darkness", "Ursula K. La Guin", 13.99, 0),
    ("Kindred", "Octavia Butler", 11.99, 1),
]
#cursor.executemany("""
    #INSERT INTO books (title, author, price, in_stock)
    #VALUES (?,?,?,?)
#""", books)

#connection.commit()

print("=== All Books ===")
cursor.execute("SELECT * FROM books")

for row in cursor.fetchall():
    status = "In Stock" if row[4] else "Out of Stock"
    print(f" {row[0]} {row[1]} by {row[2]} --${row[3]:.2f} ({status})")

cursor.execute("""
    INSERT INTO books (title, author, price, in_stock)
    VALUES (?,?,?,?)
""",("Foundation", "Issac Asimov", 13.49, 1)) 

connection.commit()

