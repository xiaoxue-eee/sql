import sqlite3

# ...
def create_database():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS StudentGrades (
        StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
        Name TEXT,
        Subject TEXT,
        Grade INTEGER
    )
    """)

    conn.commit()
    conn.close()

# ...
def add_student():
    name = input("Enter student name: ")
    subject = input("Enter subject: ")
    grade = int(input("Enter grade: "))

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO StudentGrades (Name, Subject, Grade)
    VALUES (?, ?, ?)
    """, (name, subject, grade))

    conn.commit()
    conn.close()

    print("Student successfully added!")


# ...
def display_students():
    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM StudentGrades")
    records = cursor.fetchall()

    for record in records:
        print(record)

    conn.close()

def delete_students():
    name_to_delete = input("Enter a student name to delete: ")

    conn = sqlite3.connect("school.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM StudentGrades WHERE Name = ?", (name_to_delete,))
    
    conn.commit()
    
    if cursor.rowcount > 0:
        print(f"Deleted {cursor.rowcount} record(s) for '{name_to_delete}'.")
    else:
        print(f"No student found with the name '{name_to_delete}'.")

    conn.close()

# ...
create_database()

while True:
    print("\nSTUDENT GRADES DATABASE")
    print("1. Add student")
    print("2. Display students")
    print("3. Delete students")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3": 
        delete_students()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
