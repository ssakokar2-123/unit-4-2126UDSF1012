# UML and Object Relationships

The UML class diagram is `flowcharts/uml_class_diagram.png`.

## Relationships
- `Student` inherits from abstract `Person`.
- `RegularStudent` and `ScholarshipStudent` inherit from `Student`.
- `Student` contains an `Examination` object and an `Attendance` object (composition/has-a relationships).
- `AcademicSystem` manages a collection of `Student` objects.
- `Examination` uses subject names as keys; `Subject` is included as a subject model for class identification and future extension.

## OOP principles demonstrated
- Encapsulation: private roll number and department in Student; read-only properties; controlled update method.
- Inheritance: Person → Student → RegularStudent/ScholarshipStudent.
- Abstraction: Person is abstract and requires identity().
- Polymorphism: academic_remark() is overridden in both concrete student subclasses.
- Constructors: all main domain classes initialise their state using __init__().
