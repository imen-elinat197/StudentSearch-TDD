
"""Öğrenci sorgulama isteklerini ve sonuç mesajlarını yönetir."""

from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    # GET isteğinden öğrenci numarasını al ve çevresindeki boşlukları temizle (E1).
    student_no = request.GET.get("student_no", "").strip()
    student = None

    # İlk açılışta ve boş sorgularda gösterilecek varsayılan mesaj.
    message = "Öğrenci numarası giriniz."

    # Öğrenci numarası boş değilse arama işlemini gerçekleştir.
    if student_no:
        student = find_student(STUDENTS, student_no)

        # Arama sonucuna göre kullanıcıya uygun mesajı göster.
        if student is not None:
            message = "Öğrenci bulundu."
        else:
            message = "Öğrenci bulunamadı."

    # Öğrenci bilgilerini ve sonuç mesajını HTML şablonuna gönder.
    return render(request, "students/search.html", {
        "student": student,
        "message": message,
    })
