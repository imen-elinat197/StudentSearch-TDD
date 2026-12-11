
"""Öğrenci sorgulama sisteminin Django web testleri.

S1, S2, S3, S4, S6 ve E1 senaryolarını HTTP yanıtları
ve oluşturulan HTML içeriği üzerinden doğrular.
"""


def test_s1_page_heading(client):
    """S1: Başlangıç sayfasının açılmasını ve doğru başlığı içermesini kontrol eder."""

    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_search_form(client):
    """S1: Sorgulama formunun ortak arayüz kurallarına uygunluğunu kontrol eder."""

    response = client.get("/")
    html = response.content.decode("utf-8")

    assert response.status_code == 200

    # Formun GET yöntemini ve gerekli HTML elemanlarını içerdiğini doğrula.
    assert 'method="get"' in html.lower()
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert 'id="search-button"' in html


def test_s1_initial_message(client):
    """S1: İlk açılışta kullanıcıya doğru yönlendirme mesajının gösterilmesini kontrol eder."""

    response = client.get("/")
    html = response.content.decode("utf-8")

    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html


def test_s1_no_result_card(client):
    """S1: Henüz sorgu yapılmadığında sonuç kartının oluşmamasını kontrol eder."""

    response = client.get("/")
    html = response.content.decode("utf-8")

    assert 'id="student-result"' not in html


def test_s2_successful_search(client):
    """S2: Geçerli öğrenci numarasıyla başarılı sorgulamayı kontrol eder."""

    response = client.get("/", {"student_no": "20260001"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200

    # Sonuç kartının ve öğrenci bilgilerine ait HTML elemanlarının varlığını doğrula.
    assert 'id="student-result"' in html
    assert 'id="result-student-no"' in html
    assert 'id="result-full-name"' in html

    # Doğru öğrenci bilgilerinin ve başarı mesajının gösterildiğini kontrol et.
    assert "20260001" in html
    assert "Ada Deniz" in html
    assert "Öğrenci bulundu." in html


def test_s3_second_student_search(client):
    """S3: Farklı bir öğrenci numarasıyla doğru kaydın gösterilmesini kontrol eder."""

    response = client.get("/", {"student_no": "20260002"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert 'id="result-student-no"' in html
    assert 'id="result-full-name"' in html
    assert "20260002" in html
    assert "Ege Kaya" in html
    assert "Öğrenci bulundu." in html


def test_s4_student_not_found(client):
    """S4: Kayıtlı olmayan öğrenci numarasının sonucunu kontrol eder."""

    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html

    # Başarısız sorguda sonuç kartı ve öğrenci bilgileri HTML'de bulunmamalı.
    assert 'id="student-result"' not in html
    assert 'id="result-full-name"' not in html
    assert 'id="result-student-no"' not in html


def test_s6_empty_student_search(client):
    """S6: Boş öğrenci numarasıyla yapılan sorgunun sonucunu kontrol eder."""

    response = client.get("/", {"student_no": ""})
    html = response.content.decode("utf-8")

    # Boş sorgu hata oluşturmamalı, kullanıcıya yönlendirme mesajı gösterilmeli.
    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html


def test_e1_web_spaces_first_student(client):
    """E1: Çevresinde boşluk bulunan öğrenci numarasıyla başarılı sorgulamayı kontrol eder."""

    response = client.get("/", {"student_no": " 20260001 "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert "20260001" in html
    assert "Ada Deniz" in html
    assert "Öğrenci bulundu." in html


def test_e1_web_spaces_second_student(client):
    """E1: Boşluk toleransının farklı öğrenci kayıtlarında da çalışmasını kontrol eder."""

    response = client.get("/", {"student_no": " 20260002 "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert "Ege Kaya" in html
    assert "Öğrenci bulundu." in html


def test_e1_web_only_spaces(client):
    """E1: Yalnızca boşluk içeren numaranın boş sorgu olarak değerlendirilmesini kontrol eder."""

    response = client.get("/", {"student_no": "   "})
    html = response.content.decode("utf-8")

    # Yalnızca boşluk girildiğinde bulunamadı mesajı yerine yönlendirme mesajı gösterilmeli.
    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html
