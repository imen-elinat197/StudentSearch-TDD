"""Öğrenci arama fonksiyonunun birim testleri."""

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_existing_student():
    result = find_student(STUDENTS, "20260001")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }