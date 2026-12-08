
import sqlite3

# Connect to the database
conn = sqlite3.connect("student.db")
cursor = conn.cursor()
print("Database created successfully!")


cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    address TEXT,
    age INTEGER
)
""")


value=[("Ram", "Nepal", 22),
("Hari","India",22),
("Charlie","Usa",21)]

cursor.executemany("""
INSERT INTO students (name, address, age)
VALUES (?, ?, ?)
""", value)


conn.commit()

print("Student details added successfully!")


cursor.execute("""
UPDATE students
SET age = ?, address = ?
WHERE id = ?
""", (23, "Australia", 1))


conn.commit()
print("Student details updated successfully!")
cursor.execute("""
DELETE FROM students WHERE id = ?
""", (5,))
conn.commit()
print("Student details deleted successfully!")

student_name=input("Enter the name of the student: ")
cursor.execute("""
SELECT * FROM students WHERE name = ?
""", (student_name,))
result = cursor.fetchall()
for row in result:
    print(row)
conn.close()
