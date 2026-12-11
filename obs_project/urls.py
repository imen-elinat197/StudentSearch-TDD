
"""Öğrenci sorgulama sisteminin URL yapılandırması."""

from django.urls import path

from students.views import search


# Ana sayfaya (/) gelen istekleri öğrenci sorgulama fonksiyonuna yönlendir.
urlpatterns = [
    path("", search, name="student-search"),
]
