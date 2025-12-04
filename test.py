# tests/test_student.py
from schemas.student_schema import StudentCreate
import pytest

def test_student_age_validation():
    with pytest.raises(ValueError):
        StudentCreate(name="Test", age=10, department="CS")

def test_student_valid():
    student = StudentCreate(name="John", age=20, department="CS")
    assert student.age == 20
