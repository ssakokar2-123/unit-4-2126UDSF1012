# Problem Analysis, Algorithms and Pseudocode

## Problem analysis
The system manages student identity, department, marks, attendance and academic reports. The design separates responsibilities into classes. Student types share common data and behaviour through inheritance, while the academic system coordinates records and file storage.

## Class responsibilities
- `Person` (abstract): common name and abstract identity operation.
- `Student`: roll number, name, department, examination and attendance; update details and academic remark.
- `RegularStudent`: regular student type and overridden remark.
- `ScholarshipStudent`: scholarship type and overridden remark based on average.
- `Subject`: subject name and maximum marks.
- `Examination`: marks, average and grade.
- `Attendance`: total/attended classes and percentage.
- `AcademicSystem`: add, search, update, delete, report, save and load.

## Algorithm: Add Student
1. Start.
2. Read roll number, name, department and student category.
3. Construct RegularStudent or ScholarshipStudent object.
4. Check non-empty required attributes.
5. Check roll number uniqueness in AcademicSystem.
6. If validation fails, show error; otherwise register the object.
7. Save records to CSV.
8. End.

## Algorithm: Search Student
1. Start and read roll number.
2. Search dictionary using case-insensitive roll number.
3. If found, generate and display report.
4. Otherwise display missing-record message.
5. End.

## Algorithm: Calculate Grades
1. Obtain marks from Examination.
2. If no marks, average is zero.
3. Otherwise sum marks and divide by count.
4. Apply grade thresholds: 90 A+, 80 A, 70 B, 60 C, 50 D, otherwise F.
5. Return average and grade.

## Algorithm: Attendance Tracking
1. Read total classes and attended classes.
2. Validate both are non-negative and attended does not exceed total.
3. Store counts in Attendance object.
4. Calculate attended / total × 100; if total is zero return 0.
5. Display and save attendance.

## Algorithm: Save and Load
Save: write student identity/type rows to students.csv; write subject marks to marks.csv; write attendance counts to attendance.csv.
Load: read student rows and instantiate the correct subclass; then attach marks and attendance rows to matching student objects.

## Pseudocode: Add
```
BEGIN
 INPUT roll, name, department, category
 IF category is Scholarship THEN student = ScholarshipStudent(...)
 ELSE student = RegularStudent(...)
 TRY
   AcademicSystem.add_student(student)
   AcademicSystem.save_data()
   DISPLAY success
 CATCH validation, duplicate or file error
   DISPLAY error
 END TRY
END
```

## Pseudocode: Search and Report
```
BEGIN
 INPUT roll
 student = AcademicSystem.search_student(roll)
 IF student is missing THEN DISPLAY not found
 ELSE
   average = student.Examination.average()
   grade = student.Examination.grade()
   attendance = student.Attendance.percentage()
   DISPLAY identity, department, marks, average, grade, attendance
 END IF
END
```

## Pseudocode: Update / Delete
```
BEGIN
 INPUT roll
 FIND student
 IF missing THEN DISPLAY not found
 ELSE IF operation is UPDATE
   INPUT optional name and department
   UPDATE using Student.update_details()
 ELSE
   REMOVE student from AcademicSystem collection
 END IF
 SAVE CSV FILES
END
```

## Explicit assumptions
The assignment does not prescribe a grading scale or a specific CSV schema. This project uses the documented six-grade scale and three CSV files (students, marks, attendance). The suggested classes in the assignment are implemented, with `Person` added as an abstract parent to demonstrate abstraction.
