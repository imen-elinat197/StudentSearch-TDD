"""Öğrenci arama fonksiyonunun birim testleri."""

import copy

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


def test_s8_search_does_not_modify_students():
    original = copy.deepcopy(STUDENTS)
    record_ids_before = [id(student) for student in STUDENTS]

    # Başarılı aramalar
    first_result = find_student(STUDENTS, "20260001")
    find_student(STUDENTS, "20260002")
    find_student(STUDENTS, "02026004")

    # Başarısız aramalar
    find_student(STUDENTS, "99999999")
    find_student(STUDENTS, "2026")
    find_student(STUDENTS, "")

    # Tekrarlanan arama
    second_result = find_student(STUDENTS, "20260001")

    # Liste, kayıtlar ve değerler değişmemeli
    assert STUDENTS == original
    assert len(STUDENTS) == len(original)

    # Sıralama değişmemeli
    assert [student["student_no"] for student in STUDENTS] == [
        "20260001",
        "20260002",
        "20260003",
        "02026004",
    ]
    assert [id(student) for student in STUDENTS] == record_ids_before

    # Aynı numaranın tekrar sorgusu aynı değerleri döndürmeli
    expected = {"student_no": "20260001", "full_name": "Ada Deniz"}
    assert first_result == expected
    assert second_result == expected


def test_e1_leading_trailing_spaces_first_student():
    result = find_student(STUDENTS, " 20260001 ")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }


def test_e1_leading_trailing_spaces_second_student():
    result = find_student(STUDENTS, " 20260002 ")

    assert result == {
        "student_no": "20260002",
        "full_name": "Ege Kaya",
    }


def test_e1_spaces_keep_leading_zero():
    result = find_student(STUDENTS, " 02026004 ")

    assert result == {
        "student_no": "02026004",
        "full_name": "Oğuz Eren",
    }


def test_e1_only_spaces():
    result = find_student(STUDENTS, "   ")

    assert result is None


def test_e1_inner_space_not_matched():
    result = find_student(STUDENTS, "2026 0001")

    assert result is None