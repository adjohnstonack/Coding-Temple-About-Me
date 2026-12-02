#Connect to the database

import sqlite3

connection = sqlite3.connect("music.db")
cursor = connection.cursor()

cursor.execute("PRAGMA foreign_keys = ON")

print("Connected to database")

#create the artists table

cursor.execute("""
CREATE TABLE IF NOT EXISTS artists (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    genre TEXT
)
""")

#create the albums table

cursor.execute("""
CREATE TABLE IF NOT EXISTS albums (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    year INTEGER,
    artist_id INTEGER,
    FOREIGN KEY (artist_id) REFERENCES artists(id)
)
""")

connection.commit()

print("Tables created.")

#insert artists

artists = [
    ("Taylor Swift", "Pop"),
    ("Eagles", "Rock"),
    ("Adele", "Pop")
]

cursor.executemany("""
INSERT INTO artists (name, genre)
VALUES (?, ?)
""", artists)

connection.commit()

#insert albums

albums = [
    ("1989", 2014, 1),
    ("Midnights", 2022, 1),
    ("Hotel California", 1976, 2),
    ("21", 2011, 3),
    ("30", 2021, 3)
]

cursor.executemany("""
INSERT INTO albums (title, year, artist_id)
VALUES (?, ?, ?)
""", albums)

connection.commit()

#Query artists and albums together

cursor.execute("""
SELECT albums.title,
       albums.year,
       artists.name
FROM albums
JOIN artists
ON albums.artist_id = artists.id
""")

#fetch and print results

results = cursor.fetchall()

for album in results:
    print(f"{album[0]} ({album[1]}) belongs to {album[2]}")

#close connection

connection.close()

print("Database connection closed.")