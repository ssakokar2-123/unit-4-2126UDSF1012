# Student Academic Management System – OOP

A beginner-level Python console application demonstrating object-oriented software development.

## OOP concepts
- **Classes and objects:** Person, Student, Subject, Attendance, Examination, AcademicSystem.
- **Constructor:** `__init__()` initializes object state.
- **Encapsulation:** private `Student.__roll_number` and `Student.__department`, protected-style `_name`, properties and controlled update methods.
- **Inheritance:** `RegularStudent` and `ScholarshipStudent` inherit from `Student`; `Student` inherits from abstract `Person`.
- **Abstraction:** abstract `Person` defines `identity()` as a required operation.
- **Polymorphism:** subclasses override `academic_remark()`.

## Features
Add/search/update/delete students; record marks; calculate averages and grades; record attendance and calculate percentages; display reports; persist data in CSV; validate input and handle errors.

## Requirements
Python 3.9 or later. No external packages.

## Run
```bash
python src/main.py
```

## Tests
```bash
python -m unittest discover -s tests -v
```

## CSV files
- `data/students.csv`
- `data/marks.csv`
- `data/attendance.csv`

The program creates these files if necessary when saving.

## Grade scale assumption
A+ 90–100; A 80–89.99; B 70–79.99; C 60–69.99; D 50–59.99; F below 50. The assignment does not specify grade thresholds, so this scale is a documented implementation assumption.

## GitHub (manual)
```bash
git init
git add .
git commit -m "Build OOP Student Academic Management System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/student-academic-management-oop.git
git push -u origin main
```
Replace the remote URL with your own. This project has not been uploaded to GitHub.
