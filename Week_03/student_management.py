import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="Oshen@2002",
    database="student_db"
)

# Create cursor
cursor = mydb.cursor()

print("Database connected successfully!")


def add_student():

    print("\n--- Add Student ---")

    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    sql = """
    INSERT INTO students (id, name, address, age)
    VALUES (%s, %s, %s, %s)
    """

    values = (student_id, name, address, age)

    cursor.execute(sql, values)

    mydb.commit()

    print("Student added successfully!")


def add_student():

    print("\n--- Add Student ---")

    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    sql = """
    INSERT INTO students (id, name, address, age)
    VALUES (%s, %s, %s, %s)
    """

    values = (student_id, name, address, age)

    cursor.execute(sql, values)

    mydb.commit()

    print("Student added successfully!")


def search_student():

    print("\n--- Search Student ---")

    student_id = int(input("Enter student ID: "))

    sql = "SELECT * FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))

    result = cursor.fetchone()

    if result:
        print("\nStudent Found!")
        print("ID:", result[0])
        print("Name:", result[1])
        print("Address:", result[2])
        print("Age:", result[3])

    else:
        print("Student not found!")


def update_student():

    print("\n--- Update Student ---")

    student_id = int(input("Enter student ID: "))

    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    sql = """
    UPDATE students
    SET name = %s, address = %s, age = %s
    WHERE id = %s
    """

    values = (name, address, age, student_id)

    cursor.execute(sql, values)

    mydb.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")


def delete_student():

    print("\n--- Delete Student ---")

    student_id = int(input("Enter student ID: "))

    sql = "DELETE FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))

    mydb.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")

while True:

    print("\n==============================")
    print("   STUDENT MANAGEMENT SYSTEM")
    print("==============================")

    print("1. Add Student")
    print("2. Search Student")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Exiting the program...")
        break

    else:
        print("Invalid choice! Please try again.")

# Close database connection
cursor.close()
mydb.close()

print("Database connection closed!")



import mysql.connector

# 1. Database connection
mydb = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="YOUR_PASSWORD",
    database="student_db"
)

cursor = mydb.cursor()

print("Database connected successfully!")


# 2. CREATE - Add student
def add_student():

    print("\n--- Add Student ---")

    student_id = int(input("Enter student ID: "))
    name = input("Enter student name: ")
    address = input("Enter student address: ")
    age = int(input("Enter student age: "))

    sql = """
    INSERT INTO students (id, name, address, age)
    VALUES (%s, %s, %s, %s)
    """

    values = (student_id, name, address, age)

    cursor.execute(sql, values)
    mydb.commit()

    print("Student added successfully!")


# 3. READ - Search student
def search_student():

    print("\n--- Search Student ---")

    student_id = int(input("Enter student ID: "))

    sql = "SELECT * FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))

    result = cursor.fetchone()

    if result:
        print("\nStudent Found!")
        print("ID:", result[0])
        print("Name:", result[1])
        print("Address:", result[2])
        print("Age:", result[3])
    else:
        print("Student not found!")


# 4. UPDATE - Update student
def update_student():

    print("\n--- Update Student ---")

    student_id = int(input("Enter student ID: "))

    name = input("Enter new name: ")
    address = input("Enter new address: ")
    age = int(input("Enter new age: "))

    sql = """
    UPDATE students
    SET name = %s, address = %s, age = %s
    WHERE id = %s
    """

    values = (name, address, age, student_id)

    cursor.execute(sql, values)
    mydb.commit()

    if cursor.rowcount > 0:
        print("Student updated successfully!")
    else:
        print("Student not found!")


# 5. DELETE - Delete student
def delete_student():

    print("\n--- Delete Student ---")

    student_id = int(input("Enter student ID: "))

    sql = "DELETE FROM students WHERE id = %s"

    cursor.execute(sql, (student_id,))
    mydb.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# 6. Interactive menu
try:
    while True:

        print("\n==============================")
        print("   STUDENT MANAGEMENT SYSTEM")
        print("==============================")

        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            search_student()

        elif choice == "3":
            update_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Exiting the program...")
            break

        else:
            print("Invalid choice! Please try again.")

finally:
    cursor.close()
    mydb.close()
    print("Database connection closed!")
