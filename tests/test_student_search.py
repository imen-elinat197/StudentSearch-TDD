"""Öğrenci arama fonksiyonunun birim testleri."""

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_existing_student():
    result = find_student(STUDENTS, "20260001")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }

def test_s3_find_second_student():
    result = find_student(STUDENTS, "20260002")

    assert result == {
        "student_no": "20260002",
        "full_name": "Ege Kaya",
    }


def test_s4_student_not_found():
    result = find_student(STUDENTS, "99999999")

    assert result is None

def test_s5_partial_student_number():
    result = find_student(STUDENTS, "2026")

    assert result is None


def test_s6_empty_student_number():
    result = find_student(STUDENTS, "")

    assert result is None