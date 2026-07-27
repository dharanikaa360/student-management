"""
Student Management System
--------------------------
Features: Add, Delete, Search, Update, Save to CSV
Library: csv (standard library)
"""

import csv
import os

CSV_FILE = "students.csv"
FIELDNAMES = ["roll_no", "name", "age", "course", "marks"]


def load_students():
    """Load students from CSV into a list of dicts."""
    students = []
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                students.append(row)
    return students


def save_students(students):
    """Save the full list of students to CSV (overwrites file)."""
    with open(CSV_FILE, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(students)
    print(f"Data saved to {CSV_FILE}")


def add_student(students):
    print("\n--- Add Student ---")
    roll_no = input("Roll No: ").strip()

    # Prevent duplicate roll numbers
    if any(s["roll_no"] == roll_no for s in students):
        print("A student with this roll number already exists.")
        return

    name = input("Name: ").strip()
    age = input("Age: ").strip()
    course = input("Course: ").strip()
    marks = input("Marks: ").strip()

    students.append({
        "roll_no": roll_no,
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    })
    print(f"Student '{name}' added successfully.")


def delete_student(students):
    print("\n--- Delete Student ---")
    roll_no = input("Enter Roll No to delete: ").strip()

    for s in students:
        if s["roll_no"] == roll_no:
            students.remove(s)
            print(f"Student with Roll No {roll_no} deleted.")
            return
    print("Student not found.")


def search_student(students):
    print("\n--- Search Student ---")
    key = input("Enter Roll No or Name to search: ").strip().lower()

    results = [
        s for s in students
        if key == s["roll_no"].lower() or key in s["name"].lower()
    ]

    if results:
        print_table(results)
    else:
        print("No matching student found.")


def update_student(students):
    print("\n--- Update Student ---")
    roll_no = input("Enter Roll No to update: ").strip()

    for s in students:
        if s["roll_no"] == roll_no:
            print("Leave field blank to keep current value.")
            name = input(f"Name [{s['name']}]: ").strip()
            age = input(f"Age [{s['age']}]: ").strip()
            course = input(f"Course [{s['course']}]: ").strip()
            marks = input(f"Marks [{s['marks']}]: ").strip()

            if name:
                s["name"] = name
            if age:
                s["age"] = age
            if course:
                s["course"] = course
            if marks:
                s["marks"] = marks

            print("Student updated successfully.")
            return
    print("Student not found.")


def print_table(students):
    if not students:
        print("No records to display.")
        return

    print(f"{'Roll No':<10}{'Name':<20}{'Age':<6}{'Course':<15}{'Marks':<6}")
    print("-" * 57)
    for s in students:
        print(f"{s['roll_no']:<10}{s['name']:<20}{s['age']:<6}{s['course']:<15}{s['marks']:<6}")


def view_all(students):
    print("\n--- All Students ---")
    print_table(students)


def menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. Delete Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. View All Students")
    print("6. Save to CSV")
    print("7. Exit")


def main():
    students = load_students()

    while True:
        menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            delete_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            view_all(students)
        elif choice == "6":
            save_students(students)
        elif choice == "7":
            save_students(students)  # auto-save on exit
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()
