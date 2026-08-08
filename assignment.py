import re
import statistics
from datetime import datetime

students = []
unique_subjects = set()

GRADE_BOUNDARIES = (
    ("A", 90),
    ("B", 75),
    ("C", 60),
    ("D", 40)
)

total_students = 0


class InvalidEmailError(Exception):
    pass


class InvalidPhoneError(Exception):
    pass


def validate_email(email):
    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.com$'

    if not re.match(pattern, email):
        raise InvalidEmailError("Invalid email format!")

    return True


def validate_phone(phone):
    pattern = r'^\d{10}$'

    if not re.match(pattern, phone):
        raise InvalidPhoneError(
            "Phone number must contain exactly 10 digits."
        )

    return True


def calculate_average(marks):
    if len(marks) == 0:
        return 0

    return sum(marks) / len(marks)


def assign_grade(average):
    if average >= GRADE_BOUNDARIES[0][1]:
        return GRADE_BOUNDARIES[0][0]

    elif average >= GRADE_BOUNDARIES[1][1]:
        return GRADE_BOUNDARIES[1][0]

    elif average >= GRADE_BOUNDARIES[2][1]:
        return GRADE_BOUNDARIES[2][0]

    elif average >= GRADE_BOUNDARIES[3][1]:
        return GRADE_BOUNDARIES[3][0]

    else:
        return "F"


def add_student():
    global total_students

    print("\n========== ADD STUDENT ==========")

    name = input("Enter student name: ").strip().title()

    while True:
        email = input("Enter email: ").strip()

        try:
            validate_email(email)
            break
        except InvalidEmailError as e:
            print("Error:", e)

    while True:
        phone = input("Enter phone number: ").strip()

        try:
            validate_phone(phone)
            break
        except InvalidPhoneError as e:
            print("Error:", e)

    marks = []

    number_of_subjects = int(input("Enter number of subjects: "))

    for i in range(number_of_subjects):
        subject = input(
            f"Enter subject {i + 1}: "
        ).strip().title()

        mark = float(input(f"Enter marks for {subject}: "))

        if mark < 0 or mark > 100:
            print("Invalid marks! Marks should be between 0 and 100.")
            continue

        marks.append(mark)
        unique_subjects.add(subject)

    student = {
        "name": name,
        "email": email,
        "phone": phone,
        "marks": marks
    }

    students.append(student)
    total_students += 1

    print("\nStudent added successfully!")
    print("Total students:", total_students)


def mask_email(email):
    username, domain = email.split("@")

    if len(username) <= 2:
        masked_username = "*" * len(username)
    else:
        masked_username = username[:2] + "*" * (len(username) - 2)

    return masked_username + "@" + domain


def view_report():

    print("              STUDENT REPORT")


    if len(students) == 0:
        print("No students available.")
        return

    averages = []

    for student in students:
        if not student["marks"]:
            continue

        average = calculate_average(student["marks"])
        grade = assign_grade(average)

        averages.append(average)

        print("\nName    :", student["name"])
        print("Email   :", mask_email(student["email"]))
        print("Phone   :", student["phone"])
        print("Marks   :", student["marks"])
        print("Average :", round(average, 2))
        print("Grade   :", grade)

    if averages:
        median_average = statistics.median(averages)
        print("\nMedian of all student averages:",
              round(median_average, 2))
    else:
        print("\nNo valid marks available.")

    print("Unique Subjects:", ", ".join(sorted(unique_subjects)))
    print("Total Students:", total_students)

    timestamp = datetime.now()
    print("Report Generated:",
          timestamp.strftime("%d-%m-%Y %H:%M:%S"))



def main():
    while True:
        print("\n===================================")
        print(" STUDENT RECORD VALIDATOR & ANALYZER")

        print("1. Add Student")
        print("2. View Report")
        print("3. Exit")
        

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_report()

        elif choice == "3":
            print("\nExiting program...")
            break

        else:
            print("Invalid choice! Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()