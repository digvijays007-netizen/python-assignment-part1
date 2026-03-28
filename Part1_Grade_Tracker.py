# Student Grade Tracker Assignment
# Covers Task 1, Task 2, Task 3, and Task 4

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "


def task_1():
    print("\nTASK 1 - DATA PARSING & PROFILE CLEANING")
    print("-" * 50)

    cleaned_students = []

    for student in raw_students:
        cleaned_name = student["name"].strip().title()
        cleaned_roll = int(student["roll"])
        cleaned_marks = [int(value) for value in student["marks_str"].split(", ")]

        cleaned_student = {
            "name": cleaned_name,
            "roll": cleaned_roll,
            "marks": cleaned_marks
        }
        cleaned_students.append(cleaned_student)

        valid_name = all(word.isalpha() for word in cleaned_name.split())

        print("=" * 32)
        print(f"Student : {cleaned_name}")
        print(f"Roll No : {cleaned_roll}")
        print(f"Marks   : {cleaned_marks}")
        if valid_name:
            print("✓ Valid name")
        else:
            print("✗ Invalid name")
        print("=" * 32)

    for student in cleaned_students:
        if student["roll"] == 103:
            print("\nStudent with roll number 103:")
            print("ALL CAPS  :", student["name"].upper())
            print("lowercase :", student["name"].lower())


def get_grade(mark):
    if 90 <= mark <= 100:
        return "A+"
    elif 80 <= mark <= 89:
        return "A"
    elif 70 <= mark <= 79:
        return "B"
    elif 60 <= mark <= 69:
        return "C"
    else:
        return "F"


def task_2():
    print("\nTASK 2 - MARKS ANALYSIS USING LOOPS & CONDITIONALS")
    print("-" * 50)
    print("Student:", student_name)

    for i in range(len(subjects)):
        grade = get_grade(marks[i])
        print(f"{subjects[i]} : {marks[i]} -> Grade {grade}")

    total_marks = sum(marks)
    average_marks = round(total_marks / len(marks), 2)

    highest_mark = max(marks)
    lowest_mark = min(marks)

    highest_index = marks.index(highest_mark)
    lowest_index = marks.index(lowest_mark)

    print("\nTotal marks           :", total_marks)
    print("Average marks         :", round(average_marks, 2))
    print(f"Highest scoring subject: {subjects[highest_index]} ({highest_mark})")
    print(f"Lowest scoring subject : {subjects[lowest_index]} ({lowest_mark})")

    new_subjects = []
    new_marks = []

    print("\nEnter new subjects for marks entry.")
    print("Type 'done' as the subject name to stop.")

    while True:
        subject_name = input("Enter subject name: ").strip()

        if subject_name.lower() == "done":
            break

        mark_input = input("Enter marks (0-100): ").strip()

        if not mark_input.isdigit():
            print("Warning: Invalid marks input. Please enter a numeric value.")
            continue

        mark_value = int(mark_input)

        if mark_value < 0 or mark_value > 100:
            print("Warning: Marks must be between 0 and 100.")
            continue

        new_subjects.append(subject_name)
        new_marks.append(mark_value)
        print("Entry added successfully.")

    total_subjects = len(subjects) + len(new_subjects)
    updated_total = sum(marks) + sum(new_marks)
    updated_average = round(updated_total / total_subjects, 2)

    print("\nNew subjects added:", len(new_subjects))
    print("Updated average    :", updated_average)


def task_3():
    print("\nTASK 3 - CLASS PERFORMANCE SUMMARY")
    print("-" * 50)

    pass_count = 0
    fail_count = 0
    topper_name = ""
    topper_average = 0
    total_of_averages = 0

    print(f"{'Name':18} | {'Average':7} | Status")
    print("-" * 40)

    for name, score_list in class_data:
        average = round(sum(score_list) / len(score_list), 2)

        if average >= 60:
            status = "Pass"
            pass_count += 1
        else:
            status = "Fail"
            fail_count += 1

        print(f"{name:18} | {average:7.2f} | {status}")

        total_of_averages += average

        if average > topper_average:
            topper_average = average
            topper_name = name

    class_average = round(total_of_averages / len(class_data), 2)

    print("\nStudents passed:", pass_count)
    print("Students failed:", fail_count)
    print(f"Class topper   : {topper_name} ({topper_average})")
    print("Class average  :", class_average)


def task_4():
    print("\nTASK 4 - STRING MANIPULATION UTILITY")
    print("-" * 50)

    clean_essay = essay.strip()
    print("1. Stripped essay:")
    print(clean_essay)

    print("\n2. Title Case:")
    print(clean_essay.title())

    print("\n3. Count of 'python':")
    print(clean_essay.count("python"))

    print("\n4. Replace 'python' with 'Python 🐍':")
    print(clean_essay.replace("python", "Python 🐍"))

    print("\n5. Sentences list:")
    sentences = clean_essay.split(". ")
    print(sentences)

    print("\n6. Numbered sentences:")
    for i in range(len(sentences)):
        sentence = sentences[i].strip()
        if not sentence.endswith("."):
            sentence += "."
        print(f"{i + 1}. {sentence}")


def main():
    task_1()
    task_2()
    task_3()
    task_4()


if __name__ == "__main__":
    main()
