# Student Record Management System 🎓

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)

A simple, command-line based Student Record Management System built with Python and MySQL. This application allows you to perform basic CRUD (Create, Read, Update, Delete) operations on student records.


## Features

**Add Student:** Add a new student's record (name, roll number, branch, CGPA) to the database.**Display All Students:** View a complete list of all students currently in the database.
**Search Student:** Find and display the details of a specific student using their roll number.
**Update Student:** Modify the CGPA of an existing student record.
**Delete Student:** Remove a student's record from the database.

## Tech Stack

**Backend:** Python
**Database:** MySQL
**Connector:** `mysql-connector-python`

##Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

Make sure you have the following installed:
* Python 3.x
* MySQL Server

### Installation & Setup

1.  **Clone the repository:**
    ```sh
    git clone [https://github.com/your-username/student-record-system.git](https://github.com/your-username/student-record-system.git)
    cd student-record-system
    ```

2.  **Set up the MySQL Database:**
    * Log in to your MySQL server.
    * Create the database using the provided SQL file. You can do this via the MySQL command line:
      ```sql
      mysql -u root -p < student_db.sql
      ```
    * This will create the `student_db` database and the `students` table.

3.  **Install Python dependencies:**
    Create a `requirements.txt` file with the content `mysql-connector-python` and run:
    ```sh
    pip install -r requirements.txt
    ```

4.  **Configure Database Connection:**
    Open the `student_record_system.py` file and update the database connection details with your MySQL credentials:
    ```python
    # Connect to MySQL Database
    conn = mysql.connector.connect(
        host="localhost",
        user="your_mysql_username",  # 👈 Update this
        password="your_mysql_password",# 👈 Update this
        database="student_db"
    )
    ```

5.  **Run the application:**
    ```sh
    python student_record_system.py
    ```

## Usage

Once the application is running, you will see a menu of options. Enter the number corresponding to the action you want to perform.

```
===== Student Record Management System =====
1. Add Student
2. Display All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
Enter your choice:
```

## File Structure

```
.
├── student_db.sql                # The database schema and table structure
├── student_record_system.py      # The main application logic
└── README.md                     # Project documentation
```

