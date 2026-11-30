"""
Student Academic Management System - OOP Edition
Demonstrates classes, objects, encapsulation, inheritance, polymorphism,
abstraction, CSV file handling and exception handling.
"""
import csv
from pathlib import Path
from abc import ABC, abstractmethod

ROOT = Path(__file__).resolve().parent.parent
STUDENTS_FILE = ROOT / "data" / "students.csv"
MARKS_FILE = ROOT / "data" / "marks.csv"
ATTENDANCE_FILE = ROOT / "data" / "attendance.csv"


class Subject:
    """Represents one academic subject."""
    def __init__(self, name, maximum_marks=100):
        self.name = name.strip()
        self.maximum_marks = maximum_marks
        if not self.name or maximum_marks <= 0:
            raise ValueError("Subject name and maximum marks must be valid.")


class Attendance:
    """Stores attendance counts and calculates attendance percentage."""
    def __init__(self, total_classes=0, attended_classes=0):
        self.total_classes = total_classes
        self.attended_classes = attended_classes
        self._validate()

    def _validate(self):
        if self.total_classes < 0 or self.attended_classes < 0:
            raise ValueError("Attendance counts cannot be negative.")
        if self.attended_classes > self.total_classes:
            raise ValueError("Attended classes cannot exceed total classes.")

    def record(self, total_classes, attended_classes):
        self.total_classes = total_classes
        self.attended_classes = attended_classes
        self._validate()

    def percentage(self):
        if self.total_classes == 0:
            return 0.0
        return self.attended_classes / self.total_classes * 100


class Examination:
    """Stores marks for a student and calculates academic results."""
    def __init__(self, marks=None):
        self._marks = {}
        for subject, mark in (marks or {}).items():
            self.set_mark(subject, mark)

    def set_mark(self, subject, mark):
        if not isinstance(mark, (int, float)) or not 0 <= mark <= 100:
            raise ValueError("Marks must be numeric and between 0 and 100.")
        self._marks[str(subject)] = float(mark)

    def get_marks(self):
        return dict(self._marks)

    def average(self):
        return sum(self._marks.values()) / len(self._marks) if self._marks else 0.0

    def grade(self):
        average = self.average()
        if average >= 90: return "A+"
        if average >= 80: return "A"
        if average >= 70: return "B"
        if average >= 60: return "C"
        if average >= 50: return "D"
        return "F"


class Person(ABC):
    """Abstract parent class: every person must provide a display identity."""
    def __init__(self, name):
        self._name = name.strip()
        if not self._name:
            raise ValueError("Name cannot be empty.")

    @property
    def name(self):
        return self._name

    @abstractmethod
    def identity(self):
        pass


class Student(Person):
    """Student base class with encapsulated academic information."""
    def __init__(self, roll_number, name, department, student_type="Regular"):
        super().__init__(name)
        self.__roll_number = roll_number.strip()
        self.__department = department.strip()
        self.student_type = student_type
        if not self.__roll_number or not self.__department:
            raise ValueError("Roll number and department cannot be empty.")
        self.examination = Examination()
        self.attendance = Attendance()

    @property
    def roll_number(self):
        return self.__roll_number

    @property
    def department(self):
        return self.__department

    def update_details(self, name=None, department=None):
        if name is not None:
            if not name.strip(): raise ValueError("Name cannot be empty.")
            self._name = name.strip()
        if department is not None:
            if not department.strip(): raise ValueError("Department cannot be empty.")
            self.__department = department.strip()

    def identity(self):
        return f"{self.roll_number} - {self.name}"

    def academic_remark(self):
        return f"Grade {self.examination.grade()}"


class RegularStudent(Student):
    """Concrete student type; demonstrates inheritance and polymorphism."""
    def __init__(self, roll_number, name, department):
        super().__init__(roll_number, name, department, "Regular")

    def academic_remark(self):
        return f"Regular student: Grade {self.examination.grade()}"


class ScholarshipStudent(Student):
    """Concrete student type with an overridden academic remark."""
    def __init__(self, roll_number, name, department):
        super().__init__(roll_number, name, department, "Scholarship")

    def academic_remark(self):
        if self.examination.average() >= 75:
            return f"Scholarship eligible: Grade {self.examination.grade()}"
        return f"Review scholarship: Grade {self.examination.grade()}"


class AcademicSystem:
    """Coordinates student, examination, attendance and CSV persistence."""
    def __init__(self):
        self._students = {}

    def add_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be registered.")
        key = student.roll_number.casefold()
        if key in self._students:
            raise ValueError("A student with this roll number already exists.")
        self._students[key] = student

    def search_student(self, roll_number):
        return self._students.get(roll_number.strip().casefold())

    def update_student(self, roll_number, name=None, department=None):
        student = self.search_student(roll_number)
        if student is None:
            raise LookupError("Student record not found.")
        student.update_details(name, department)
        return student

    def delete_student(self, roll_number):
        key = roll_number.strip().casefold()
        if key not in self._students:
            raise LookupError("Student record not found.")
        return self._students.pop(key)

    def all_students(self):
        return sorted(self._students.values(), key=lambda s: s.roll_number.casefold())

    def save_data(self):
        ROOT.joinpath("data").mkdir(exist_ok=True)
        with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number","name","department","student_type"])
            for s in self.all_students():
                writer.writerow([s.roll_number,s.name,s.department,s.student_type])
        with open(MARKS_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number","subject","marks"])
            for s in self.all_students():
                for subject, mark in s.examination.get_marks().items():
                    writer.writerow([s.roll_number,subject,mark])
        with open(ATTENDANCE_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["roll_number","total_classes","attended_classes"])
            for s in self.all_students():
                writer.writerow([s.roll_number,s.attendance.total_classes,s.attendance.attended_classes])

    def load_data(self):
        self._students.clear()
        if not STUDENTS_FILE.exists():
            return
        with open(STUDENTS_FILE, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                cls = ScholarshipStudent if row["student_type"] == "Scholarship" else RegularStudent
                self.add_student(cls(row["roll_number"],row["name"],row["department"]))
        if MARKS_FILE.exists():
            with open(MARKS_FILE,newline="",encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    student=self.search_student(row["roll_number"])
                    if student: student.examination.set_mark(row["subject"],float(row["marks"]))
        if ATTENDANCE_FILE.exists():
            with open(ATTENDANCE_FILE,newline="",encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    student=self.search_student(row["roll_number"])
                    if student:
                        student.attendance.record(int(row["total_classes"]),int(row["attended_classes"]))

    def generate_report(self, roll_number):
        s=self.search_student(roll_number)
        if s is None: raise LookupError("Student record not found.")
        return {
            "roll_number":s.roll_number, "name":s.name, "department":s.department,
            "type":s.student_type, "marks":s.examination.get_marks(),
            "average":round(s.examination.average(),2), "grade":s.examination.grade(),
            "total_classes":s.attendance.total_classes,
            "attended_classes":s.attendance.attended_classes,
            "attendance":round(s.attendance.percentage(),2),
            "remark":s.academic_remark()
        }


def read_marks_input():
    raw=input("Enter subject marks as Subject:Mark, separated by commas: ")
    result={}
    for item in raw.split(","):
        if ":" not in item: raise ValueError("Use Subject:Mark format.")
        subject,mark=item.split(":",1)
        result[subject.strip()]=float(mark.strip())
    return result


def menu():
    print("\n===== STUDENT ACADEMIC MANAGEMENT SYSTEM (OOP) =====")
    print("1. Add student\n2. Search student / report\n3. Update student")
    print("4. Delete student\n5. Enter / update marks\n6. Record attendance")
    print("7. List students\n8. Save records\n9. Load records\n0. Save and exit")


def run_app():
    system=AcademicSystem()
    try:
        system.load_data()
    except (OSError, ValueError, KeyError) as error:
        print(f"Could not load records: {error}")
    while True:
        menu()
        choice=input("Choose an option: ").strip()
        try:
            if choice=="1":
                roll=input("Roll number: ")
                name=input("Name: ")
                dept=input("Department: ")
                kind=input("Student type (R=Regular, S=Scholarship): ").strip().upper()
                cls=ScholarshipStudent if kind=="S" else RegularStudent
                system.add_student(cls(roll,name,dept))
                system.save_data()
                print("Student registered successfully.")
            elif choice=="2":
                roll=input("Roll number: ")
                report=system.generate_report(roll)
                print(f"\n{report['roll_number']} | {report['name']} | {report['department']}")
                print(f"Marks: {report['marks']} | Average: {report['average']} | Grade: {report['grade']}")
                print(f"Attendance: {report['attended_classes']}/{report['total_classes']} ({report['attendance']}%)")
                print(report["remark"])
            elif choice=="3":
                roll=input("Roll number: ")
                name=input("New name (blank to keep): ").strip()
                dept=input("New department (blank to keep): ").strip()
                system.update_student(roll,name or None,dept or None)
                system.save_data()
                print("Student updated.")
            elif choice=="4":
                system.delete_student(input("Roll number: "))
                system.save_data()
                print("Student deleted.")
            elif choice=="5":
                student=system.search_student(input("Roll number: "))
                if not student: raise LookupError("Student record not found.")
                for subject,mark in read_marks_input().items():
                    student.examination.set_mark(subject,mark)
                system.save_data()
                print("Marks saved.")
            elif choice=="6":
                student=system.search_student(input("Roll number: "))
                if not student: raise LookupError("Student record not found.")
                total=int(input("Total classes held: "))
                attended=int(input("Classes attended: "))
                student.attendance.record(total,attended)
                system.save_data()
                print(f"Attendance recorded: {student.attendance.percentage():.2f}%")
            elif choice=="7":
                for s in system.all_students():
                    print(f"{s.identity()} | {s.department} | {s.student_type}")
                if not system.all_students(): print("No student records.")
            elif choice=="8":
                system.save_data(); print("Records saved.")
            elif choice=="9":
                system.load_data(); print("Records loaded.")
            elif choice=="0":
                system.save_data(); print("Records saved. Goodbye!"); break
            else:
                print("Invalid menu choice.")
        except (ValueError, TypeError, LookupError, OSError) as error:
            print(f"Error: {error}")


if __name__=="__main__":
    run_app()
