import sqlite3

# Connect to database
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    grade INTEGER NOT NULL,
    gpa REAL
)
""")

conn.commit()


# CREATE
def add_student(name, grade, gpa):
    cursor.execute("""
    INSERT INTO students(name, grade, gpa)
    VALUES (?, ?, ?)
    """, (name, grade, gpa))
    conn.commit()


# READ ALL
def get_all_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()


# READ ONE
def get_student_by_id(student_id):
    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )
    return cursor.fetchone()


# UPDATE
def update_student_gpa(student_id, new_gpa):
    cursor.execute("""
    UPDATE students
    SET gpa = ?
    WHERE id = ?
    """, (new_gpa, student_id))
    conn.commit()


# DELETE
def delete_student(student_id):
    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )
    conn.commit()


# -----------------
# Main Program
# -----------------

# Optional: Start fresh each run
cursor.execute("DELETE FROM students")
conn.commit()

# Add students
add_student("Alice", 10, 3.8)
add_student("Bob", 11, 3.4)
add_student("Charlie", 12, 3.9)
add_student("Diana", 9, 3.6)

print("\n=== ALL STUDENTS ===")
for student in get_all_students():
    print(student)

print("\n=== STUDENT ID 2 ===")
print(get_student_by_id(2))

print("\n=== UPDATING GPA ===")
update_student_gpa(2, 3.7)

print(get_student_by_id(2))

print("\n=== DELETING STUDENT ID 3 ===")
delete_student(3)

print("\n=== FINAL STUDENT LIST ===")
for student in get_all_students():
    print(student)

conn.close()