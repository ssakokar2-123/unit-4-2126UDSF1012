# Exception Handling Report

| Condition | Handling in implementation |
|---|---|
| Empty name, roll number or department | `ValueError` during object construction or update |
| Duplicate roll number | `ValueError` from `AcademicSystem.add_student()` |
| Marks below 0 or above 100 | `ValueError` from `Examination.set_mark()` |
| Invalid attendance counts | `ValueError` from `Attendance` validation |
| Student not found | `LookupError` from update, delete and report operations |
| Wrong object type | `TypeError` when registering a non-Student |
| CSV file errors | `OSError` caught in menu workflow |
| Invalid menu selection | Friendly message; application continues |
| Invalid numeric conversion | `ValueError` caught by menu exception handler |

The application catches expected input, lookup and file errors at the menu boundary so the program can continue rather than terminating unexpectedly. Malformed CSV content may still require correction by the user; the program does not silently rewrite corrupt files.
