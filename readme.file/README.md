# Student Attendance and Performance System

## Project Overview

The Student Attendance and Performance System is a Python-based,
menu-driven console application designed to manage student details,
record daily attendance, maintain subject marks, and analyse academic
performance.

The application helps identify students with low attendance or low
academic scores and generates a progress summary for each student.

## Project Objectives

-   Add and view student information.
-   Record daily attendance.
-   Calculate attendance percentages.
-   Store subject assessment marks.
-   Calculate average scores.
-   Rank students based on average marks.
-   Identify students with low attendance.
-   Identify students with low academic performance.
-   Categorize students based on their average scores.
-   Generate student progress summaries.

## Technologies Used

-   **Programming Language:** Python
-   **Data Storage:** TXT file using JSON serialization
-   **Built-in Modules:** `json`, `os`
-   **Development Environment:** VS Code, IDLE, or Google Colab

## Python Concepts Used

-   Variables and data types
-   Lists
-   Dictionaries and nested dictionaries
-   User-defined functions
-   Conditional statements (`if`, `elif`, `else`)
-   `for` and `while` loops
-   List comprehension
-   Lambda functions
-   Exception handling (`try` and `except`)
-   File handling
-   Built-in modules
-   Type casting
-   Sorting and `enumerate()`
-   Dictionary method `setdefault()`

## Project Modules

  -----------------------------------------------------------------------
  Module                              Description
  ----------------------------------- -----------------------------------
  Student Management                  Add and view student details.

  Daily Attendance                    Record students as present or
                                      absent for a date.

  Attendance Percentage               Calculate each student's attendance
                                      percentage.

  Subject Marks                       Add assessment marks for different
                                      subjects.

  Average Score                       Calculate the average of recorded
                                      marks.

  Student Ranking                     Rank students by average score.

  Low Attendance Identification       Identify students with attendance
                                      below 75%.

  Low Performance Identification      Identify students with an average
                                      below 40%.

  Performance Categories              Assign a category based on average
                                      marks.

  Progress Summary                    Display attendance and academic
                                      performance details.
  -----------------------------------------------------------------------

## Performance Categories

  Average Score   Category
  --------------- -------------------
  90--100         Excellent
  75--89.99       Very Good
  60--74.99       Good
  40--59.99       Average
  Below 40        Needs Improvement

**Attendance threshold:** Students with attendance below 75% are
identified as having low attendance.

These thresholds are project-defined and can be changed to match
institute requirements.

## Project Structure

``` text
Student-Attendance-Performance-System/
├── student_system.py
├── student_data.txt
└── README.md
```

The `student_data.txt` file is created automatically when the program
saves data. It stores student records in JSON format.

## How to Run the Project

### 1. Install Python

Install Python on your computer if it is not already installed.

### 2. Open the Project Folder

Open the folder containing `student_system.py` in VS Code or a terminal.

### 3. Run the Program

``` bash
python student_system.py
```

### 4. Use the Menu

Enter the number corresponding to the operation you want to perform.
Follow the prompts to add students, record attendance, enter marks, and
view reports.

## Sample Application Menu

``` text
==========================================
 STUDENT ATTENDANCE AND PERFORMANCE SYSTEM
==========================================

1. Add Student
2. View Students
3. Mark Daily Attendance
4. Attendance Percentage
5. Add Subject Marks
6. Calculate Average Score
7. Student Ranking
8. Low Attendance Identification
9. Low Performance Identification
10. Performance Categories
11. Progress Summary
12. Save Data
13. Exit

Enter your choice:
```

## Data Storage

The application uses Python file handling with the `json` module to save
and retrieve student records in `student_data.txt`.

Keep this file in the same folder as the Python program. Do not delete
it if you want to retain previously saved records.

## Future Enhancements

-   Add options to update and delete student details.
-   Validate attendance dates.
-   Add subject-wise performance reports.
-   Connect the application to a MySQL database.
-   Generate PDF reports.
-   Create a graphical user interface.
-   Build a dashboard for attendance and performance analytics.

## Expected Outcome

This project demonstrates how Python can organize structured student
information and produce useful academic insights. It provides practical
experience with data structures, functions, exception handling, file
handling, and basic data analysis.

## Author

**Sharon Darla**\
Python Project \| Data Analytics

## Conclusion

The Student Attendance and Performance System is a beginner-friendly
Python project that combines student management, attendance tracking,
and academic performance analysis. It helps identify students who may
need additional academic or attendance support.
