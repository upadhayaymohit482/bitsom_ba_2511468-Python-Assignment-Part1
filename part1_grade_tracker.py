# part1_grade_tracker.py
# Python Assignment Part 1 - Student Grade Tracker
# This file contains all 4 tasks for the assignment.

# ==========================================================
# TASK 1 — Data Parsing & Profile Cleaning
# ==========================================================

print("\n" + "=" * 60)
print("TASK 1 — Data Parsing & Profile Cleaning")
print("=" * 60)

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

cleaned_students = []

for student in raw_students:
    # Clean the name
    cleaned_name = student["name"].strip().title()

    # Convert roll number from string to integer
    cleaned_roll = int(student["roll"])

    # Convert marks string into a list of integers
    marks_list = [int(mark.strip()) for mark in student["marks_str"].split(",")]

    # Validate name: every word should contain only alphabetic characters
    is_valid_name = all(word.isalpha() for word in cleaned_name.split())

    if is_valid_name:
        print(f"{cleaned_name} : ✓ Valid name")
    else:
        print(f"{cleaned_name} : ✗ Invalid name")

    # Store cleaned data
    cleaned_student = {
        "name": cleaned_name,
        "roll": cleaned_roll,
        "marks": marks_list
    }
    cleaned_students.append(cleaned_student)

    # Print profile card
    print("=" * 32)
    print(f"Student : {cleaned_name}")
    print(f"Roll No : {cleaned_roll}")
    print(f"Marks   : {marks_list}")
    print("=" * 32)

# Print name in uppercase and lowercase for roll number 103
for student in cleaned_students:
    if student["roll"] == 103:
        print("\nStudent with Roll No 103:")
        print("ALL CAPS  :", student["name"].upper())
        print("lowercase :", student["name"].lower())
        break


# ==========================================================
# TASK 2 — Marks Analysis Using Loops & Conditionals
# ==========================================================

print("\n" + "=" * 60)
print("TASK 2 — Marks Analysis Using Loops & Conditionals")
print("=" * 60)

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print(f"Student Name: {student_name}")
print("-" * 40)
print("Subject-wise Marks and Grades:")

for i in range(len(subjects)):
    subject = subjects[i]
    score = marks[i]

    if 90 <= score <= 100:
        grade = "A+"
    elif 80 <= score <= 89:
        grade = "A"
    elif 70 <= score <= 79:
        grade = "B"
    elif 60 <= score <= 69:
        grade = "C"
    else:
        grade = "F"

    print(f"{subject:10} : {score} -> Grade {grade}")

total_marks = sum(marks)
average_marks = round(total_marks / len(marks), 2)

highest_marks = max(marks)
lowest_marks = min(marks)

highest_index = marks.index(highest_marks)
lowest_index = marks.index(lowest_marks)

highest_subject = subjects[highest_index]
lowest_subject = subjects[lowest_index]

print("-" * 40)
print(f"Total Marks           : {total_marks}")
print(f"Average Marks         : {average_marks}")
print(f"Highest Scoring       : {highest_subject} ({highest_marks})")
print(f"Lowest Scoring        : {lowest_subject} ({lowest_marks})")

# While loop marks-entry system
# To keep the file easy to run and evaluate, simulated entries are used here.
print("-" * 40)
print("Marks Entry System")

simulated_entries = [
    ("Biology", "82"),
    ("History", "76"),
    ("Art", "abc"),       # Invalid: non-numeric
    ("Economics", "105"), # Invalid: out of range
    ("done", "")
]

new_subject_count = 0
entry_index = 0

while True:
    new_subject = simulated_entries[entry_index][0].strip()
    print(f"Enter subject name: {new_subject}")

    if new_subject.lower() == "done":
        break

    new_marks_input = simulated_entries[entry_index][1].strip()
    print(f"Enter marks for {new_subject} (0-100): {new_marks_input}")

    # Validate marks input
    if not new_marks_input.isdigit():
        print("Warning: Invalid input. Marks must be a numeric value.")
        entry_index += 1
        continue

    new_marks = int(new_marks_input)

    if new_marks < 0 or new_marks > 100:
        print("Warning: Marks must be between 0 and 100.")
        entry_index += 1
        continue

    subjects.append(new_subject)
    marks.append(new_marks)
    new_subject_count += 1
    print(f"{new_subject} added successfully.")

    entry_index += 1

updated_total = sum(marks)
updated_average = round(updated_total / len(marks), 2)

print("-" * 40)
print(f"Number of new subjects added : {new_subject_count}")
print(f"Updated Average Marks        : {updated_average}")


# ==========================================================
# TASK 3 — Class Performance Summary
# ==========================================================

print("\n" + "=" * 60)
print("TASK 3 — Class Performance Summary")
print("=" * 60)

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

pass_count = 0
fail_count = 0
topper_name = ""
topper_avg = 0
total_class_avg = 0

print(f"{'Name':18} | {'Average':7} | {'Status'}")
print("-" * 42)

for name, student_marks in class_data:
    avg = round(sum(student_marks) / len(student_marks), 2)

    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    print(f"{name:18} | {avg:7.2f} | {status}")

    if avg > topper_avg:
        topper_avg = avg
        topper_name = name

    total_class_avg += avg

class_average = round(total_class_avg / len(class_data), 2)

print("-" * 42)
print(f"Students Passed : {pass_count}")
print(f"Students Failed : {fail_count}")
print(f"Class Topper    : {topper_name} ({topper_avg})")
print(f"Class Average   : {class_average}")


# ==========================================================
# TASK 4 — String Manipulation Utility
# ==========================================================

print("\n" + "=" * 60)
print("TASK 4 — String Manipulation Utility")
print("=" * 60)

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

# Step 1: Strip leading and trailing whitespace
clean_essay = essay.strip()
print("Step 1 - Clean Essay:")
print(clean_essay)
print()

# Step 2: Convert to Title Case
title_case_essay = clean_essay.title()
print("Step 2 - Title Case:")
print(title_case_essay)
print()

# Step 3: Count occurrences of "python"
python_count = clean_essay.count("python")
print("Step 3 - Count of 'python':")
print(python_count)
print()

# Step 4: Replace "python" with "Python 🐍"
replaced_essay = clean_essay.replace("python", "Python 🐍")
print("Step 4 - Replaced Essay:")
print(replaced_essay)
print()

# Step 5: Split into sentences
sentences = clean_essay.split(". ")
print("Step 5 - List of Sentences:")
print(sentences)
print()

# Step 6: Print numbered sentences
print("Step 6 - Numbered Sentences:")
for i, sentence in enumerate(sentences, start=1):
    if not sentence.endswith("."):
        sentence += "."
    print(f"{i}. {sentence}")
