import sqlite3

# ---------------- DATABASE SETUP -----------------
def create_table():
    conn = sqlite3.connect("exams.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            exam_name TEXT NOT NULL,
            subject TEXT NOT NULL,
            exam_date TEXT,
            total_marks INTEGER
        )
    """)
    conn.commit()
    conn.close()

# ---------------- CRUD OPERATIONS -----------------
def add_exam(exam_name, subject, exam_date, total_marks):
    conn = sqlite3.connect("exams.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO exams (exam_name, subject, exam_date, total_marks) VALUES (?, ?, ?, ?)",
                   (exam_name, subject, exam_date, total_marks))
    conn.commit()
    conn.close()
    print(f"Exam '{exam_name}' added successfully!")

def view_exams():
    conn = sqlite3.connect("exams.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM exams")
    rows = cursor.fetchall()
    conn.close()
    if not rows:
        print("No exams found.")
    else:
        for row in rows:
            print(f"ID: {row[0]}, Exam: {row[1]}, Subject: {row[2]}, Date: {row[3]}, Marks: {row[4]}")

def update_exam(eid, exam_name, subject, exam_date, total_marks):
    conn = sqlite3.connect("exams.db")
    cursor = conn.cursor()
    cursor.execute("""UPDATE exams 
                      SET exam_name=?, subject=?, exam_date=?, total_marks=? 
                      WHERE id=?""",
                   (exam_name, subject, exam_date, total_marks, eid))
    conn.commit()
    conn.close()
    print("Exam record updated successfully!")

def delete_exam(eid):
    conn = sqlite3.connect("exams.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM exams WHERE id=?", (eid,))
    conn.commit()
    conn.close()
    print("Exam deleted successfully!")

# ---------------- MAIN PROGRAM -----------------
def main():
    create_table()

    while True:
        print("\n===== Online Exam Management System =====")
        print("1. Add Exam")
        print("2. View Exams")
        print("3. Update Exam")
        print("4. Delete Exam")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            exam_name = input("Enter Exam Name: ")
            subject = input("Enter Subject: ")
            exam_date = input("Enter Exam Date (YYYY-MM-DD): ")
            total_marks = int(input("Enter Total Marks: "))
            add_exam(exam_name, subject, exam_date, total_marks)

        elif choice == "2":
            view_exams()

        elif choice == "3":
            eid = int(input("Enter Exam ID to update: "))
            exam_name = input("Enter New Exam Name: ")
            subject = input("Enter New Subject: ")
            exam_date = input("Enter New Date (YYYY-MM-DD): ")
            total_marks = int(input("Enter New Total Marks: "))
            update_exam(eid, exam_name, subject, exam_date, total_marks)

        elif choice == "4":
            eid = int(input("Enter Exam ID to delete: "))
            delete_exam(eid)

        elif choice == "5":
            print("Exiting... Thank you!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
