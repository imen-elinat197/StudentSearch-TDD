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