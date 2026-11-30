import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
import main

class OOPSystemTests(unittest.TestCase):
    def setUp(self):
        self.system=main.AcademicSystem()
        self.reg=main.RegularStudent("CS01","Asha","Computer")
        self.sch=main.ScholarshipStudent("CS02","Ravi","Computer")
        self.system.add_student(self.reg)
        self.system.add_student(self.sch)

    def test_student_inheritance_and_identity(self):
        self.assertIsInstance(self.reg,main.Student)
        self.assertEqual(self.reg.identity(),"CS01 - Asha")

    def test_encapsulation_properties(self):
        self.assertEqual(self.reg.roll_number,"CS01")
        self.assertEqual(self.reg.department,"Computer")
        original = self.reg.roll_number
        self.reg.__roll_number = "changed"  # creates a separate public attribute; private value remains unchanged
        self.assertEqual(self.reg.roll_number, original)

    def test_abstract_class(self):
        with self.assertRaises(TypeError):
            main.Person("No concrete identity")

    def test_duplicate_student(self):
        with self.assertRaises(ValueError):
            self.system.add_student(main.RegularStudent("cs01","Other","IT"))

    def test_marks_grade(self):
        self.reg.examination.set_mark("Python",90)
        self.reg.examination.set_mark("Maths",80)
        self.assertEqual(self.reg.examination.average(),85)
        self.assertEqual(self.reg.examination.grade(),"A")

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            self.reg.examination.set_mark("Python",101)

    def test_attendance(self):
        self.reg.attendance.record(40,36)
        self.assertEqual(self.reg.attendance.percentage(),90)
        with self.assertRaises(ValueError):
            self.reg.attendance.record(10,11)

    def test_polymorphism(self):
        self.sch.examination.set_mark("OOP",80)
        self.assertIn("Scholarship eligible",self.sch.academic_remark())
        self.assertIn("Regular student",self.reg.academic_remark())

    def test_update_delete_missing(self):
        self.system.update_student("CS01",name="Asha Patil")
        self.assertEqual(self.reg.name,"Asha Patil")
        self.system.delete_student("CS02")
        with self.assertRaises(LookupError):
            self.system.search_student("CS02") or (_ for _ in ()).throw(LookupError())

    def test_csv_round_trip(self):
        self.reg.examination.set_mark("Python",91)
        self.reg.attendance.record(20,18)
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            old=(main.ROOT,main.STUDENTS_FILE,main.MARKS_FILE,main.ATTENDANCE_FILE)
            main.ROOT=root
            main.STUDENTS_FILE=root/"data"/"students.csv"
            main.MARKS_FILE=root/"data"/"marks.csv"
            main.ATTENDANCE_FILE=root/"data"/"attendance.csv"
            self.system.save_data()
            loaded=main.AcademicSystem(); loaded.load_data()
            self.assertEqual(loaded.search_student("CS01").examination.average(),91)
            self.assertEqual(loaded.search_student("CS01").attendance.percentage(),90)
            main.ROOT,main.STUDENTS_FILE,main.MARKS_FILE,main.ATTENDANCE_FILE=old

    def test_report(self):
        self.reg.examination.set_mark("OOP",75)
        self.reg.attendance.record(10,8)
        report=self.system.generate_report("CS01")
        self.assertEqual(report["grade"],"B")
        self.assertEqual(report["attendance"],80)

if __name__=="__main__":
    unittest.main(verbosity=2)
