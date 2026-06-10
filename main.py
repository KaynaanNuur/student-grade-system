from database import connect_db

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Students (
        StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
        FirstName TEXT NOT NULL,
        LastName TEXT NOT NULL,
        Email TEXT UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Courses (
        CourseID INTEGER PRIMARY KEY AUTOINCREMENT,
        CourseName TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Grades (
        GradeID INTEGER PRIMARY KEY AUTOINCREMENT,
        StudentID INTEGER,
        CourseID INTEGER,
        Grade REAL,
        FOREIGN KEY(StudentID) REFERENCES Students(StudentID),
        FOREIGN KEY(CourseID) REFERENCES Courses(CourseID)
    )
    """)

    conn.commit()
    conn.close()


def add_student():
    first_name = input("Enter first name: ")
    last_name = input("Enter last name: ")
    email = input("Enter email: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO Students (FirstName, LastName, Email)
    VALUES (?, ?, ?)
    """, (first_name, last_name, email))

    conn.commit()
    conn.close()

    print("Student added successfully.")


def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Students")

    students = cursor.fetchall()

    print("\nStudents:")
    print("----------------------------")

    for student in students:
        print(student)

    conn.close()


def add_course():
    course_name = input("Enter course name: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO Courses (CourseName)
    VALUES (?)
    """, (course_name,))

    conn.commit()
    conn.close()

    print("Course added successfully.")


def view_courses():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Courses")

    courses = cursor.fetchall()

    print("\nCourses:")
    print("----------------------------")

    for course in courses:
        print(course)

    conn.close()


def add_grade():
    student_id = input("Enter Student ID: ")
    course_id = input("Enter Course ID: ")
    grade = input("Enter Grade: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO Grades (StudentID, CourseID, Grade)
    VALUES (?, ?, ?)
    """, (student_id, course_id, grade))

    conn.commit()
    conn.close()

    print("Grade added successfully.")


def view_transcript():
    student_id = input("Enter Student ID: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        Students.FirstName,
        Students.LastName,
        Courses.CourseName,
        Grades.Grade
    FROM Grades
    JOIN Students ON Grades.StudentID = Students.StudentID
    JOIN Courses ON Grades.CourseID = Courses.CourseID
    WHERE Students.StudentID = ?
    """, (student_id,))

    results = cursor.fetchall()

    print("\nTranscript")
    print("----------------------------")

    for row in results:
        print(f"\nStudent: {row[0]} {row[1]}")
        print(f"Course: {row[2]}")
        print(f"Grade: {row[3]}")

    conn.close()


def calculate_gpa():
    student_id = input("Enter Student ID: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT AVG(Grade)
    FROM Grades
    WHERE StudentID = ?
    """, (student_id,))

    result = cursor.fetchone()

    conn.close()

    if result[0] is not None:
        average = result[0]
        gpa = (average / 100) * 4

        print(f"\nAverage Grade: {average:.2f}")
        print(f"GPA: {gpa:.2f}")
    else:
        print("No grades found for this student.")


def update_student():
    student_id = input("Enter Student ID: ")
    new_email = input("Enter new email: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE Students
    SET Email = ?
    WHERE StudentID = ?
    """, (new_email, student_id))

    conn.commit()
    conn.close()

    print("Student updated successfully.")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    DELETE FROM Students
    WHERE StudentID = ?
    """, (student_id,))

    conn.commit()
    conn.close()

    print("Student deleted successfully.")


def menu():
    while True:
        print("\n===== Student Grade System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add Course")
        print("4. View Courses")
        print("5. Add Grade")
        print("6. View Transcript")
        print("7. Calculate GPA")
        print("8. Update Student")
        print("9. Delete Student")
        print("10. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            add_course()

        elif choice == "4":
            view_courses()

        elif choice == "5":
            add_grade()

        elif choice == "6":
            view_transcript()

        elif choice == "7":
            calculate_gpa()

        elif choice == "8":
            update_student()

        elif choice == "9":
            delete_student()

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


create_tables()
menu()