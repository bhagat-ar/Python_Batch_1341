import mysql.connector
import os
from dotenv import load_dotenv
from mysql.connector import Error
load_dotenv(override=True)

# Connect to MySQL
conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "root"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE"),
    port=int(os.getenv("MYSQL_PORT", "3306"))
)
print("Database connected successfully!")

# Function to Execute INSERT, UPDATE and DELETE
def execute_write(query, values=()):
    if conn is None or not conn.is_connected():
        print("Database is not connected.")
        return False

    cursor = None

    try:
        cursor = conn.cursor()
        cursor.execute(query, values)

        conn.commit()

        return True

    except Error as e:
        conn.rollback()
        print("Database Error:", e)
        return False

    finally:
        if cursor is not None:
            cursor.close()


# Function to Execute SELECT Queries
def fetch_data(query, values=()):
    if conn is None or not conn.is_connected():
        print("Database is not connected.")
        return []

    cursor = None

    try:
        cursor = conn.cursor()
        cursor.execute(query, values)

        records = cursor.fetchall()

        return records

    except Error as e:
        print("Database Error:", e)
        return []

    finally:
        if cursor is not None:
            cursor.close()


# Function to Accept Valid Fee Amount
def get_valid_amount(message):
    while True:
        try:
            amount = float(input(message))

            if amount < 0:
                print("Amount cannot be negative.")
            else:
                return amount

        except ValueError:
            print("Please enter a valid numeric amount.")

# A. Student Record Management
# Function 1: add_student()

def add_student():

    try:
        reg_no = int(input("Enter Registration Number: "))
        student_name = input("Enter Student Name: ")
        course_name = input("Enter Course Name: ")

        total_fees = get_valid_amount("Enter Total Fees: ")
        paid_fees = get_valid_amount("Enter Paid Fees: ")

        if not student_name or not course_name:
            print("Name and Course cannot be empty.")
            return

        if paid_fees > total_fees:
            print("Paid fees cannot exceed total fees.")
            return

        query = "INSERT INTO students(reg_no, student_name, course_name,total_fees, paid_fees) VALUES (%s, %s, %s, %s, %s)"
        values = (reg_no,student_name,course_name,total_fees,paid_fees)

        if execute_write(query, values):
            print("Student Added Successfully!")

    except ValueError:
        print("Please enter a valid registration number.")

    except Exception as e:
        print("Error:", e)


# Function 2: update_student()
def update_student():

    try:
        reg_no = int(input("Enter Registration Number: "))
        query = "SELECT * FROM students WHERE reg_no = %s"
        record = fetch_data(query, (reg_no,))

        if not record:
            print("Student Not Found!")
            return

        print("Enter New Student Details")

        student_name = input("Enter New Name: ")
        course_name = input("Enter New Course: ")

        total_fees = get_valid_amount("Enter New Total Fees: ")
        paid_fees = get_valid_amount("Enter New Paid Fees: ")

        if not student_name or not course_name:
            print("Name and Course cannot be empty.")
            return

        if paid_fees > total_fees:
            print("Paid fees cannot exceed total fees.")
            return

        query = "UPDATE students SET student_name = %s, course_name = %s,total_fees = %s,paid_fees = %s WHERE reg_no = %s"
        values = (student_name,course_name,total_fees,paid_fees,reg_no)

        if execute_write(query, values):
            print("Student Updated Successfully!")

    except ValueError:
        print("Invalid Registration Number.")

    except Exception as e:
        print("Error:", e)

# Function 3: delete_student()
def delete_student():
    try:
        reg_no = int(input("Enter Registration Number: "))
        query = "DELETE FROM students WHERE reg_no = %s"

        if execute_write(query, (reg_no,)):
            print("Student Deleted Successfully!")

    except ValueError:
        print("Please enter a valid Registration Number.")

    except Exception as e:
        print("Error:", e)

# Function 4: view_all_students()
def view_all_students():
    query = "SELECT * FROM students ORDER BY reg_no"
    records = fetch_data(query)

    if records:
        print("\n========== ALL STUDENTS ==========")
        for row in records:
            print("--------------------------------")
            print("Registration No:", row[0])
            print("Student Name:", row[1])
            print("Course Name:", row[2])
            print("Total Fees:", row[3])
            print("Paid Fees:", row[4])

        print("--------------------------------")
    else:
        print("No Student Records Found!")

# Function 5: search_student_by_reg()
def search_student_by_reg():
    try:
        reg_no = int(input("Enter Registration Number: "))

        query = "SELECT * FROM students WHERE reg_no = %s"
        records = fetch_data(query, (reg_no,))

        if records:
            print("\nStudent Record Found!")

            for row in records:
                print("Registration No:", row[0])
                print("Student Name:", row[1])
                print("Course Name:", row[2])
                print("Total Fees:", row[3])
                print("Paid Fees:", row[4])

        else:
            print("Student Not Found!")

    except ValueError:
        print("Invalid Registration Number.")

    except Exception as e:
        print("Error:", e)

# Function 6: view_students_by_course()
def view_students_by_course():
    course_name = input("Enter Course Name: ").strip()
    query = "SELECT * FROM students WHERE course_name = %s"

    records = fetch_data(query, (course_name,))

    if records:
        print("\nStudents Enrolled in", course_name)

        for row in records:
            print("--------------------------------")
            print("Registration No:", row[0])
            print("Student Name:", row[1])
            print("Course:", row[2])
            print("Total Fees:", row[3])
            print("Paid Fees:", row[4])

    else:
        print("No Students Found in This Course!")

# B. Fee Management and Analysis
# Function 7: calculate_total_revenue()

def calculate_total_revenue():
    query = "SELECT SUM(paid_fees) FROM students"
    records = fetch_data(query)

    if records:
        revenue = records[0][0] or 0
        print("Total Revenue Collected:", revenue)

# Function 8: calculate_pending_fees()
def calculate_pending_fees():
    query = "SELECT SUM(total_fees - paid_fees) FROM students"
    records = fetch_data(query)

    if records:
        pending = records[0][0] or 0

        print("Total Pending Fees:", pending)

# Function 9: count_total_students()
def count_total_students():
    query = "SELECT COUNT(*) FROM students"
    records = fetch_data(query)

    if records:
        print("Total Registered Students:", records[0][0])

# Function 10: count_students_by_course()
def count_students_by_course():
    query = "SELECT course_name,COUNT(*) AS Total_Students FROM students GROUP BY course_name ORDER BY course_name"
    records = fetch_data(query)

    print("\nCourse-wise Student Count")

    for row in records:
        print("Course:", row[0])
        print("Total Students:", row[1])
        print("-------------------------")

# Function 11: count_completed_students()
def count_completed_students():

    query = "SELECT COUNT(*)FROM students WHERE paid_fees = total_fees"
    records = fetch_data(query)

    if records:
        print("Students with Completed Fees:", records[0][0])

# Function 12: count_pending_students()
def count_pending_students():

    query = "SELECT COUNT(*)FROM students WHERE paid_fees < total_fees"
    records = fetch_data(query)

    if records:
        print("Students with Pending Fees:", records[0][0])

# Function 13: display_pending_fees_status()
def display_pending_fees_status():

    query = """SELECT reg_no,student_name,course_name,total_fees,paid_fees,(total_fees - paid_fees) AS Pending_Fees
        FROM students WHERE paid_fees < total_fees ORDER BY Pending_Fees DESC """
    records = fetch_data(query)

    if records:
        print("\n========== PENDING FEES STATUS ==========")

        for row in records:
            print("--------------------------------------")
            print("Registration No:", row[0])
            print("Student Name:", row[1])
            print("Course Name:", row[2])
            print("Total Fees:", row[3])
            print("Paid Fees:", row[4])
            print("Pending Fees:", row[5])

    else:
        print("No Pending Fees Found!")

# C. Additional Analysis
# Function 14: display_course_revenue()
def display_course_revenue():

    query = """ SELECT course_name,SUM(paid_fees) AS Total_Revenue FROM students
        GROUP BY course_name ORDER BY Total_Revenue DESC """
    records = fetch_data(query)

    print("\n========== COURSE-WISE REVENUE ==========")

    for row in records:
        print("Course Name:", row[0])
        print("Total Revenue:", row[1])
        print("--------------------------------")

# Function 15: display_top_fee_pending_students()
def display_top_fee_pending_students():

    query = """SELECT reg_no,student_name,course_name,(total_fees - paid_fees) AS Pending_Fees FROM students
        WHERE paid_fees < total_fees ORDER BY Pending_Fees DESC """
    records = fetch_data(query)

    if records:
        print("\n========== TOP PENDING FEE STUDENTS ==========")

        for row in records:
            print("--------------------------------")
            print("Registration No:", row[0])
            print("Student Name:", row[1])
            print("Course Name:", row[2])
            print("Pending Fees:", row[3])

    else:
        print("No Pending Fee Students Found!")

# Function 16: display_course_fee_summary()
def display_course_fee_summary():

    query = """SELECT course_name, SUM(total_fees) AS Total_Fees, SUM(paid_fees) AS Collected_Fees, SUM(total_fees - paid_fees)
      AS Pending_Fees FROM students GROUP BY course_name ORDER BY course_name """
    records = fetch_data(query)

    print("\n========== COURSE FEE SUMMARY ==========")

    for row in records:
        print("--------------------------------------")
        print("Course Name:", row[0])
        print("Total Fees:", row[1])
        print("Collected Fees:", row[2])
        print("Pending Fees:", row[3])

# Main Menu Function

def main():

    while True:

        try:
            print("\n")
            print("==============================================")
            print("       STUDENT MANAGEMENT SYSTEM")
            print("==============================================")

            print("1.  Add Student")
            print("2.  Update Student")
            print("3.  Delete Student")
            print("4.  View All Students")
            print("5.  Search Student by Registration Number")
            print("6.  View Students by Course")
            print("7.  Calculate Total Revenue")
            print("8.  Calculate Total Pending Fees")
            print("9.  Count Total Students")
            print("10. Course-wise Student Count")
            print("11. Count Students with Completed Fees")
            print("12. Count Students with Pending Fees")
            print("13. Display Pending Fees Status")
            print("14. Display Course-wise Revenue")
            print("15. Display Students with Highest Pending Fees")
            print("16. Display Course-wise Fee Summary")
            print("0.  Exit")
            print("==============================================")

            choice = int(input("Enter Your Choice: "))

            if choice == 1:
                add_student()

            elif choice == 2:
                update_student()

            elif choice == 3:
                delete_student()

            elif choice == 4:
                view_all_students()

            elif choice == 5:
                search_student_by_reg()

            elif choice == 6:
                view_students_by_course()

            elif choice == 7:
                calculate_total_revenue()

            elif choice == 8:
                calculate_pending_fees()

            elif choice == 9:
                count_total_students()

            elif choice == 10:
                count_students_by_course()

            elif choice == 11:
                count_completed_students()

            elif choice == 12:
                count_pending_students()

            elif choice == 13:
                display_pending_fees_status()

            elif choice == 14:
                display_course_revenue()

            elif choice == 15:
                display_top_fee_pending_students()

            elif choice == 16:
                display_course_fee_summary()

            elif choice == 0:
                print("\nThank You!")
                print("Student Management System Closed.")
                break

            else:
                print("Invalid Choice! Please Select Between 0 and 16.")

        except ValueError:
            print("Invalid Input! Please Enter a Number.")

        except Exception as e:
            print("Unexpected Error:", e)


# Run Main Program
if conn is not None and conn.is_connected():

    try:
        main()

    except KeyboardInterrupt:
        print("\nProgram Interrupted.")

    finally:
        if conn.is_connected():
            conn.close()

        print("Database Connection Closed.")

else:
    print("Unable to Start: Database Connection Failed.")

