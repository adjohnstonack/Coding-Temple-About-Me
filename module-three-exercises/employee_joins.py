import sqlite3

# Create in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# -----------------------------
# Create Tables
# -----------------------------

cursor.execute("""
CREATE TABLE departments (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    location TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    role TEXT NOT NULL,
    salary REAL NOT NULL,
    department_id INTEGER,
    FOREIGN KEY (department_id) REFERENCES departments(id)
)
""")

cursor.execute("""
CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    employee_id INTEGER,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
)
""")

# -----------------------------
# Insert Sample Data
# -----------------------------

departments = [
    (1, "Engineering", "New York"),
    (2, "Human Resources", "Chicago"),
    (3, "Marketing", "Los Angeles"),
    (4, "Finance", "Dallas")  # no employees
]

cursor.executemany(
    "INSERT INTO departments VALUES (?, ?, ?)",
    departments
)

employees = [
    (1, "Alice Johnson", "Software Engineer", 95000, 1),
    (2, "Bob Smith", "Senior Developer", 110000, 1),
    (3, "Carol Davis", "QA Engineer", 85000, 1),
    (4, "David Wilson", "HR Manager", 78000, 2),
    (5, "Emma Brown", "Recruiter", 65000, 2),
    (6, "Frank Miller", "Marketing Manager", 82000, 3),
    (7, "Grace Lee", "Marketing Specialist", 70000, 3),
    (8, "Henry Taylor", "Data Analyst", 88000, 1)
]

cursor.executemany(
    "INSERT INTO employees VALUES (?, ?, ?, ?, ?)",
    employees
)

projects = [
    (1, "Website Redesign", 1),
    (2, "Mobile App Launch", 2),
    (3, "Employee Onboarding Program", 4),
    (4, "Social Media Campaign", 6)
]

cursor.executemany(
    "INSERT INTO projects VALUES (?, ?, ?)",
    projects
)

conn.commit()

# -----------------------------
# Query 1
# Employees with Department Name
# -----------------------------

print("\nQUERY 1: Employees with Department Names")
print("-" * 60)

cursor.execute("""
SELECT e.name, e.role, d.name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.id
""")

for row in cursor.fetchall():
    print(
        f"Employee: {row[0]} | "
        f"Role: {row[1]} | "
        f"Department: {row[2]}"
    )

# -----------------------------
# Query 2
# All Departments (including empty)
# -----------------------------

print("\nQUERY 2: All Departments (LEFT JOIN)")
print("-" * 60)

cursor.execute("""
SELECT d.name, e.name
FROM departments d
LEFT JOIN employees e
ON d.id = e.department_id
ORDER BY d.name
""")

for row in cursor.fetchall():
    employee = row[1] if row[1] else "No Employees"

    print(
        f"Department: {row[0]} | "
        f"Employee: {employee}"
    )

# -----------------------------
# Query 3
# Employees and Projects
# -----------------------------

print("\nQUERY 3: Employees and Projects They Lead")
print("-" * 60)

cursor.execute("""
SELECT e.name, p.title
FROM employees e
LEFT JOIN projects p
ON e.id = p.employee_id
ORDER BY e.name
""")

for row in cursor.fetchall():
    project = row[1] if row[1] else "No Project"

    print(
        f"Employee: {row[0]} | "
        f"Project: {project}"
    )

# -----------------------------
# Query 4
# Employees Without Projects
# -----------------------------

print("\nQUERY 4: Employees Without Projects")
print("-" * 60)

cursor.execute("""
SELECT e.name
FROM employees e
LEFT JOIN projects p
ON e.id = p.employee_id
WHERE p.id IS NULL
""")

for row in cursor.fetchall():
    print(row[0])

# -----------------------------
# Query 5
# Projects + Lead + Department
# -----------------------------

print("\nQUERY 5: Projects, Leads, and Departments")
print("-" * 60)

cursor.execute("""
SELECT p.title,
       e.name,
       d.name
FROM projects p
JOIN employees e
    ON p.employee_id = e.id
JOIN departments d
    ON e.department_id = d.id
""")

for row in cursor.fetchall():
    print(
        f"Project: {row[0]} | "
        f"Lead: {row[1]} | "
        f"Department: {row[2]}"
    )

# Close Connection
conn.close()