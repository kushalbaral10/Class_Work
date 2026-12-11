
import sqlite3

# Connect to database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()


# Create student table
def create_table():
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            address TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)
    conn.commit()
    print("Student table created successfully!")


#Add student

def add_student(student_id, name, address, age):
    cursor.execute("""
        INSERT INTO students (id, name, address, age)
        VALUES (?, ?, ?, ?)
    """, (student_id, name, address, age))

    conn.commit()
    print("Student added successfully!")


#Update student

def update_student(student_id, name, address, age):
    cursor.execute("""
        UPDATE students
        SET name = ?, address = ?, age = ?
        WHERE id = ?
    """, (name, address, age, student_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")


#Delete student

def delete_student(student_id):
    cursor.execute("""
        DELETE FROM students
        WHERE id = ?
    """, (student_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# #Search student

def search_student(student_id):
    cursor.execute("""
        SELECT * FROM students
        WHERE id = ?
    """, (student_id,))

    student = cursor.fetchone()

    if student:
        print("\nStudent Details:")
        print("ID:", student[0])
        print("Name:", student[1])
        print("Address:", student[2])
        print("Age:", student[3])
    else:
        print("Student not found!")


# Test each function individually

if __name__ == "__main__":

    create_table()

    print("\n--- TEST ADD STUDENT ---")
    add_student(2, "Kushal Baral", "Nelson Street, Auckland, New Zealand", 24)

    print("\n--- TEST SEARCH STUDENT ---")
    search_student(1)

    print("\n--- TEST UPDATE STUDENT ---")
    update_student(2, "Kushal Baral", "Pokhara, Nepal", 25)

    print("\n--- TEST SEARCH AFTER UPDATE ---")
    search_student(1)

    print("\n--- TEST DELETE STUDENT ---")
    # delete_student(1)

    print("\n--- TEST SEARCH AFTER DELETE ---")
    search_student(2)

    # Close database connection
    conn.close()
