# Viva Questions and Answers

1. **What is OOP?** Object-oriented programming organises a program around objects that combine data and behaviour.
2. **What is a class?** A class is a blueprint used to create objects.
3. **What is an object?** An object is an instance of a class with its own state.
4. **What is a constructor?** `__init__()` initialises an object's attributes when it is created.
5. **What is encapsulation?** It groups data and methods and controls access to internal state. Student uses private roll number and department attributes.
6. **What is inheritance?** A child class reuses and extends a parent class. RegularStudent and ScholarshipStudent inherit from Student.
7. **What is polymorphism?** The same method call can behave differently for different object types. Both student subclasses override academic_remark().
8. **What is abstraction?** It defines required behaviour while hiding implementation details. Person is abstract and requires identity().
9. **Why use an abstract base class?** To prevent incomplete Person objects and require concrete subclasses to implement identity().
10. **What is the role of AcademicSystem?** It coordinates student registration, search, update, delete, reports and persistence.
11. **How are marks stored?** Examination stores a dictionary mapping subject names to numeric marks.
12. **How is average calculated?** Sum of marks divided by the number of subjects; zero if no marks exist.
13. **How is attendance percentage calculated?** Attended classes divided by total classes multiplied by 100; zero when no classes are recorded.
14. **Why use CSV files?** CSV is a simple text-based format that can be read by Python and spreadsheet software.
15. **Why are there three CSV files?** Student identity, marks and attendance have different row structures and are stored separately.
16. **How are duplicate roll numbers prevented?** AcademicSystem uses a case-insensitive dictionary key and rejects an existing key.
17. **What happens if a student is missing?** Update/delete/report operations raise LookupError, which is caught and shown as a friendly message.
18. **What is exception handling?** Handling runtime errors so the application can respond safely rather than unexpectedly stopping.
19. **How did you test the system?** Unit tests check OOP concepts, validation, CRUD operations, calculations, attendance and CSV persistence.
20. **What are the limitations?** It is a local console program with CSV storage and no authentication or concurrent access.
21. **What can be improved?** GUI, configurable subjects and grades, PDF report export, backups and access control.

## Short presentation script
"Good morning. My project is the Student Academic Management System developed using Python object-oriented programming. I designed classes for Student, Examination, Attendance and AcademicSystem. I used inheritance for RegularStudent and ScholarshipStudent, encapsulation for student details, an abstract Person class for abstraction, and overridden academic_remark methods to demonstrate polymorphism. The program supports student management, marks, grades, attendance and reports. It stores information in CSV files and handles invalid data and missing records through exception handling. I verified the main functionality using automated unit tests."
