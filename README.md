# Student Management System

A simple command-line Student Management System built with Python's standard `csv` library — no external dependencies.

## Features

- **Add Student** — add a new record (roll no, name, age, course, marks); prevents duplicate roll numbers.
- **Delete Student** — remove a record by roll number.
- **Search Student** — search by roll number (exact) or name (partial match).
- **Update Student** — edit any field of an existing record; press Enter to keep current values.
- **Save to CSV** — persist all records to `students.csv`. Data also auto-saves on exit.
- **View All Students** — list every record in a formatted table.

## Requirements

- Python 3.6+
- No external libraries — only the built-in `csv` and `os` modules.

## How to Run

```bash
python student_management.py
```

You'll see a menu:

```
===== Student Management System =====
1. Add Student
2. Delete Student
3. Search Student
4. Update Student
5. View All Students
6. Save to CSV
7. Exit
```

Enter the number of the action you want and follow the prompts.

## Data Storage

Records are stored in `students.csv` (created automatically in the same folder as the script) with these columns:

| roll_no | name | age | course | marks |
|---------|------|-----|--------|-------|

- On startup, the program loads any existing `students.csv`.
- Choosing **Save to CSV** writes the current in-memory data to disk immediately.
- Exiting via option **7** also auto-saves, so you won't lose changes.

## Project Structure

```
student_mgmt/
├── student_management.py   # main program
├── students.csv             # data file (created after first save)
└── README.md
```

## Possible Extensions

- Sort students by marks or name
- Export a summary report (average marks, top student, etc.)
- Add input validation (e.g., age must be numeric)
- Add a GUI using `tkinter`# student-management
