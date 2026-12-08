"""S1 - Başlangıç ekranı görünüm testleri."""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_search_form(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'method="get"' in html.lower()
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert 'id="search-button"' in html


def test_s1_initial_message(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html


def test_s1_no_result_card(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert 'id="student-result"' not in html
def test_s2_successful_search(client):
    response = client.get("/", {"student_no": "20260001"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert 'id="result-student-no"' in html
    assert 'id="result-full-name"' in html
    assert "20260001" in html
    assert "Ada Deniz" in html
    assert "Öğrenci bulundu." in html

def test_s3_second_student_search(client):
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
    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html
    assert 'id="result-full-name"' not in html
    assert 'id="result-student-no"' not in html


def test_s6_empty_student_search(client):
    response = client.get("/", {"student_no": ""})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html


    

def test_e1_web_spaces_first_student(client):
    response = client.get("/", {"student_no": " 20260001 "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert "20260001" in html
    assert "Ada Deniz" in html
    assert "Öğrenci bulundu." in html


def test_e1_web_spaces_second_student(client):
    response = client.get("/", {"student_no": " 20260002 "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-result"' in html
    assert "Ege Kaya" in html
    assert "Öğrenci bulundu." in html


def test_e1_web_only_spaces(client):
    response = client.get("/", {"student_no": "   "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html