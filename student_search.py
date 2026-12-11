"""Öğrenci arama işlevi."""


def find_student(students, student_no):
    """Numarası tam eşleşen öğrenci kaydını veya None döndürür."""

    student_no = student_no.strip()

    for student in students:
        if student["student_no"] == student_no:
            return student

    return None