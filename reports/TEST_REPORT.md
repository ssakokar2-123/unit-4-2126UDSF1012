# Testing Report

Command: `python -m unittest discover -s tests -v`

Exit code: 0

```text
\nSpreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_abstract_class (test_oop_system.OOPSystemTests.test_abstract_class) ... ok
test_attendance (test_oop_system.OOPSystemTests.test_attendance) ... ok
test_csv_round_trip (test_oop_system.OOPSystemTests.test_csv_round_trip) ... ok
test_duplicate_student (test_oop_system.OOPSystemTests.test_duplicate_student) ... ok
test_encapsulation_properties (test_oop_system.OOPSystemTests.test_encapsulation_properties) ... ok
test_invalid_marks (test_oop_system.OOPSystemTests.test_invalid_marks) ... ok
test_marks_grade (test_oop_system.OOPSystemTests.test_marks_grade) ... ok
test_polymorphism (test_oop_system.OOPSystemTests.test_polymorphism) ... ok
test_report (test_oop_system.OOPSystemTests.test_report) ... ok
test_student_inheritance_and_identity (test_oop_system.OOPSystemTests.test_student_inheritance_and_identity) ... ok
test_update_delete_missing (test_oop_system.OOPSystemTests.test_update_delete_missing) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

Coverage includes constructors, inheritance, abstract class enforcement, encapsulation behaviour, duplicate roll numbers, mark validation, average and grade calculation, attendance validation, polymorphic method overrides, update/delete behaviour, CSV save/load round trip and report generation.

Manual interactive user testing should also be performed on the student's computer.
