import sqlite3

# Create in-memory database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create tables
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

# Insert departments
departments = [
    (1, "Engineering", "New York"),
    (2, "Human Resources", "Chicago"),
    (3, "Marketing", "Los Angeles"),
    (4, "Finance", "Dallas")  # No employees assigned
]

cursor.executemany(
    "INSERT INTO departments VALUES (?, ?, ?)",
    departments
)

# Insert employees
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

# Insert projects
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

# ----------------------------------------
# Query 1
# List all employees with their department name
# ----------------------------------------
print("\nQUERY 1: Employees with Department Names (INNER JOIN)")
print("-" * 60)

cursor.execute("""
SELECT e.name, e.role, d.name
FROM employees e
INNER JOIN departments d
ON e.department_id = d.id
""")

for row in cursor.fetchall():
    print(f"Employee: {row20} Role: {row22} Department: {row[2]}")

# ----------------------------------------
# Query 2
# List all departments, even those with no employees
# ----------------------------------------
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
    print(f"Department: {row20} Employee: {employee}")

# ----------------------------------------
# Query 3
# List all employees and the projects they lead
# ----------------------------------------
print("\nQUERY 3: Employees and Projects They Lead (LEFT JOIN)")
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
    print(f"Employee: {row20} Project: {project}")

# ----------------------------------------
# Query 4
# Employees who don't lead any project
# ----------------------------------------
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

# ----------------------------------------
# Query 5
# Projects with lead and department name
# ----------------------------------------
print("\nQUERY 5: Projects with Lead and Department")
print("-" * 60)

cursor.execute("""
SELECT p.title, e.name, d.name
FROM projects p
JOIN employees e
    ON p.employee_id = e.id
JOIN departments d
    ON e.department_id = d.id
""")

for row in cursor.fetchall():
    print(
        f"Project: {row30} "
        f"Lead: {row20} "
        f"Department: {row[2]}"
    )

conn.close()