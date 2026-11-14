'''
 Student Attendance performance system project



 '''


import json
import os

FILE_NAME = "student_data.txt"
students = {}

# 1. LOAD DATA
def load_data():
    global students

    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                students = json.load(file)
        except (json.JSONDecodeError, IOError):
            students = {}

# 2. SAVE DATA
def save_data():
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(students, file, indent=4)
    except IOError:
        print("Error saving data!")

# 3. ADD STUDENT
def add_student():

    sid = input("Enter Student ID: ")

    if sid in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")
    course = input("Enter Course: ")

    students[sid] = {
        "name": name,
        "course": course,
        "attendance": {},
        "marks": {}
    }

    save_data()
    print("Student added successfully!")

# 4. VIEW STUDENTS
def view_students():

    if not students:
        print("No students found!")
        return

    for sid, details in students.items():
        print("\nStudent ID:", sid)
        print("Name:", details["name"])
        print("Course:", details["course"])

# 5. MARK DAILY ATTENDANCE
def mark_attendance():

    if not students:
        print("No students available!")
        return

    date = input("Enter Date (DD-MM-YYYY): ")

    for sid, details in students.items():

        if date in details["attendance"]:
            print("Attendance already marked for", details["name"])
            continue

        print("\nStudent:", details["name"])
        status = input("Enter P for Present or A for Absent: ").upper()

        if status == "P":
            details["attendance"][date] = "Present"

        elif status == "A":
            details["attendance"][date] = "Absent"

        else:
            print("Invalid attendance input!")

    save_data()
    print("Attendance updated!")

# 6. CALCULATE ATTENDANCE PERCENTAGE
def attendance_percentage(student):

    attendance = student["attendance"]
    total_days = len(attendance)

    if total_days == 0:
        return 0

    present_days = sum(
        1 for status in attendance.values()
        if status == "Present"
    )

    return (present_days / total_days) * 100

# 7. VIEW ATTENDANCE
def view_attendance():

    if not students:
        print("No students available!")
        return

    for sid, details in students.items():

        percentage = attendance_percentage(details)

        print(
            details["name"],
            "- Attendance:",
            round(percentage, 2), "%"
        )

# 8. ADD SUBJECT MARKS
def add_marks():

    sid = input("Enter Student ID: ")

    if sid not in students:
        print("Student not found!")
        return

    subject = input("Enter Subject Name: ")

    try:
        marks = float(input("Enter Marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

        students[sid]["marks"].setdefault(subject, []).append(marks)

        save_data()
        print("Marks added successfully!")

    except ValueError:
        print("Please enter valid marks!")

# 9. CALCULATE AVERAGE SCORE
def calculate_average(student):

    all_marks = [
        mark
        for subject_marks in student["marks"].values()
        for mark in subject_marks
    ]

    if not all_marks:
        return 0

    return sum(all_marks) / len(all_marks)

# 10. STUDENT RANKING
def student_ranking():

    ranking = sorted(
        students.items(),
        key=lambda item: calculate_average(item[1]),
        reverse=True
    )

    print("\n------ STUDENT RANKING ------")

    for rank, (sid, details) in enumerate(ranking, start=1):

        if not details["marks"]:
            continue

        print(
            rank,
            details["name"],
            "- Average:",
            round(calculate_average(details), 2)
        )

# 11. LOW ATTENDANCE IDENTIFICATION
def low_attendance():

    print("\n------ LOW ATTENDANCE STUDENTS ------")

    found = False

    for sid, details in students.items():

        percentage = attendance_percentage(details)

        if details["attendance"] and percentage < 75:
            print(details["name"], "-", round(percentage, 2), "%")
            found = True

    if not found:
        print("No low-attendance students found.")

# 12. LOW PERFORMANCE IDENTIFICATION
def low_performance():

    print("\n------ LOW PERFORMANCE STUDENTS ------")

    found = False

    for sid, details in students.items():

        if details["marks"]:
            average = calculate_average(details)

            if average < 40:
                print(details["name"], "- Average:", round(average, 2))
                found = True

    if not found:
        print("No low-performance students found.")

# 13. PERFORMANCE CATEGORIES
def performance_category(average):

    if average >= 90:
        return "Excellent"

    elif average >= 75:
        return "Very Good"

    elif average >= 60:
        return "Good"

    elif average >= 40:
        return "Average"

    else:
        return "Needs Improvement"

def view_categories():

    print("\n------ PERFORMANCE CATEGORIES ------")

    for sid, details in students.items():

        if not details["marks"]:
            print(details["name"], "- Marks not available")
            continue

        average = calculate_average(details)

        print(
            details["name"],
            "-",
            performance_category(average)
        )

# 14. PROGRESS SUMMARY
def progress_summary():

    print("\n========== STUDENT PROGRESS SUMMARY ==========")

    if not students:
        print("No student records available!")
        return

    for sid, details in students.items():

        attendance = attendance_percentage(details)
        average = calculate_average(details)

        print("\nStudent ID:", sid)
        print("Name:", details["name"])
        print("Course:", details["course"])
        print("Attendance:", round(attendance, 2), "%")

        if details["marks"]:
            print("Average Marks:", round(average, 2))
            print("Performance:", performance_category(average))

            if average < 40:
                print("Alert: Low Academic Performance")
        else:
            print("Average Marks: Not Available")
            print("Performance: Not Available")

        if details["attendance"] and attendance < 75:
            print("Alert: Low Attendance")

        print("----------------------------------------")

# 15. MAIN MENU
def main():

    load_data()

    while True:

        print("\n==========================================")
        print(" STUDENT ATTENDANCE AND PERFORMANCE SYSTEM")
        print("==========================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Daily Attendance")
        print("4. Attendance Percentage")
        print("5. Add Subject Marks")
        print("6. Calculate Average Score")
        print("7. Student Ranking")
        print("8. Low Attendance Identification")
        print("9. Low Performance Identification")
        print("10. Performance Categories")
        print("11. Progress Summary")
        print("12. Save Data")
        print("13. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                add_student()

            elif choice == 2:
                view_students()

            elif choice == 3:
                mark_attendance()

            elif choice == 4:
                view_attendance()

            elif choice == 5:
                add_marks()

            elif choice == 6:
                for sid, details in students.items():
                    if details["marks"]:
                        print(
                            details["name"],
                            "- Average:",
                            round(calculate_average(details), 2)
                        )
                    else:
                        print(details["name"], "- Marks not available")

            elif choice == 7:
                student_ranking()

            elif choice == 8:
                low_attendance()

            elif choice == 9:
                low_performance()

            elif choice == 10:
                view_categories()

            elif choice == 11:
                progress_summary()

            elif choice == 12:
                save_data()
                print("Data saved successfully!")

            elif choice == 13:
                save_data()
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice! Select 1-13.")

        except ValueError:
            print("Please enter a valid number!")

# START PROJECT
main()
