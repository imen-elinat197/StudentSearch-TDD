
"""Öğrenci arama fonksiyonunun birim testleri.

S2, S3, S4, S5, S6, S8 ve E1 senaryolarını doğrular.
"""

import copy

from student_data import STUDENTS
from student_search import find_student


def test_s2_find_existing_student():
    """S2: Geçerli öğrenci numarasının doğru kaydı döndürmesini kontrol eder."""

    result = find_student(STUDENTS, "20260001")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }


def test_s3_find_second_student():
    """S3: Arama fonksiyonunun farklı bir öğrenci kaydını bulmasını kontrol eder."""

    result = find_student(STUDENTS, "20260002")

    assert result == {
        "student_no": "20260002",
        "full_name": "Ege Kaya",
    }


def test_s4_student_not_found():
    """S4: Kayıtlı olmayan öğrenci numarası için None dönmesini kontrol eder."""

    result = find_student(STUDENTS, "99999999")

    assert result is None


def test_s5_partial_student_number():
    """S5: Kısmi öğrenci numaralarının eşleşme oluşturmamasını kontrol eder."""

    result = find_student(STUDENTS, "2026")

    assert result is None


def test_s6_empty_student_number():
    """S6: Boş öğrenci numarası için None dönmesini kontrol eder."""

    result = find_student(STUDENTS, "")

    assert result is None


def test_s8_search_does_not_modify_students():
    """S8: Arama işlemlerinin öğrenci verilerini değiştirmediğini kontrol eder."""

    # Arama öncesindeki verilerin bağımsız bir kopyasını oluştur.
    original = copy.deepcopy(STUDENTS)

    # Öğrenci kayıtlarının nesne kimliklerini karşılaştırmak için sakla.
    record_ids_before = [id(student) for student in STUDENTS]

    # Farklı öğrenci numaralarıyla başarılı aramalar gerçekleştir.
    first_result = find_student(STUDENTS, "20260001")
    find_student(STUDENTS, "20260002")
    find_student(STUDENTS, "02026004")

    # Geçersiz, kısmi ve boş numaralarla başarısız aramalar gerçekleştir.
    find_student(STUDENTS, "99999999")
    find_student(STUDENTS, "2026")
    find_student(STUDENTS, "")

    # İlk öğrenci numarasını tekrar sorgula.
    second_result = find_student(STUDENTS, "20260001")

    # Öğrenci bilgilerinin ve kayıt sayısının değişmediğini doğrula.
    assert STUDENTS == original
    assert len(STUDENTS) == len(original)

    # Öğrenci kayıtlarının başlangıçtaki sırasını koruduğunu doğrula.
    assert [student["student_no"] for student in STUDENTS] == [
        "20260001",
        "20260002",
        "20260003",
        "02026004",
    ]

    # Mevcut öğrenci kayıtlarının başka nesnelerle değiştirilmediğini doğrula.
    assert [id(student) for student in STUDENTS] == record_ids_before

    # Aynı öğrenci numarası tekrar sorgulandığında aynı bilgiler dönmeli.
    expected = {"student_no": "20260001", "full_name": "Ada Deniz"}
    assert first_result == expected
    assert second_result == expected


def test_e1_leading_trailing_spaces_first_student():
    """E1: Baştaki ve sondaki boşlukların ilk öğrencinin bulunmasını engellemediğini kontrol eder."""

    result = find_student(STUDENTS, " 20260001 ")

    assert result == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }


def test_e1_leading_trailing_spaces_second_student():
    """E1: Boşluk toleransının farklı öğrenci kayıtlarında da çalışmasını kontrol eder."""

    result = find_student(STUDENTS, " 20260002 ")

    assert result == {
        "student_no": "20260002",
        "full_name": "Ege Kaya",
    }


def test_e1_spaces_keep_leading_zero():
    """E1: Boşluklar temizlenirken numaranın başındaki sıfırın korunmasını kontrol eder."""

    result = find_student(STUDENTS, " 02026004 ")

    assert result == {
        "student_no": "02026004",
        "full_name": "Oğuz Eren",
    }


def test_e1_only_spaces():
    """E1: Yalnızca boşluk içeren sorgunun boş sorgu olarak değerlendirilmesini kontrol eder."""

    result = find_student(STUDENTS, "   ")

    assert result is None


def test_e1_inner_space_not_matched():
    """E1: Numaranın içerisindeki boşlukların temizlenmediğini kontrol eder."""

    result = find_student(STUDENTS, "2026 0001")

    assert result is None
