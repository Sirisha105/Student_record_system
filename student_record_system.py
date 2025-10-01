import mysql.connector

# Connect to MySQL Database
conn = mysql.connector.connect(
    host="localhost",
    user="root",        # your MySQL username
    password="root",# your MySQL password
    database="student_db"
)
cursor = conn.cursor()

# Function to add student
def add_student():
    name = input("Enter Student Name: ")
    roll_no = input("Enter Roll Number: ")
    branch = input("Enter Branch: ")
    cgpa = float(input("Enter CGPA: "))

    try:
        cursor.execute("INSERT INTO students (name, roll_no, branch, cgpa) VALUES (%s, %s, %s, %s)",
                       (name, roll_no, branch, cgpa))
        conn.commit()
        print("✅ Student added successfully!")
    except mysql.connector.Error as err:
        print("❌ Error:", err)

# Function to display all students
def display_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    if rows:
        print("\n--- Student Records ---")
        for row in rows:
            print(f"ID: {row[0]}, Name: {row[1]}, Roll No: {row[2]}, Branch: {row[3]}, CGPA: {row[4]}")
    else:
        print("No records found.")

# Function to search student by roll number
def search_student():
    roll_no = input("Enter Roll Number to Search: ")
    cursor.execute("SELECT * FROM students WHERE roll_no = %s", (roll_no,))
    row = cursor.fetchone()
    if row:
        print(f"\nID: {row[0]}, Name: {row[1]}, Roll No: {row[2]}, Branch: {row[3]}, CGPA: {row[4]}")
    else:
        print("❌ Student not found.")

# Function to update student details
def update_student():
    roll_no = input("Enter Roll Number of Student to Update: ")
    new_cgpa = float(input("Enter New CGPA: "))
    cursor.execute("UPDATE students SET cgpa = %s WHERE roll_no = %s", (new_cgpa, roll_no))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Student updated successfully!")
    else:
        print("❌ Student not found.")

# Function to delete student
def delete_student():
    roll_no = input("Enter Roll Number of Student to Delete: ")
    cursor.execute("DELETE FROM students WHERE roll_no = %s", (roll_no,))
    conn.commit()
    if cursor.rowcount > 0:
        print("✅ Student deleted successfully!")
    else:
        print("❌ Student not found.")

# Main Menu
def main():
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            display_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.")

main()

# Close connection when program ends
cursor.close()
conn.close()
