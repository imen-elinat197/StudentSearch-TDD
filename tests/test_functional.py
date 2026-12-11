
"""Öğrenci sorgulama sisteminin Selenium tarayıcı testleri.

S1, S2, S4 ve S7 senaryoları gerçek tarayıcı üzerinden test edilir.
Testlerden önce Django sunucusu ayrı bir terminalde başlatılmalıdır.
"""

import os
import unittest

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):

    def setUp(self):
        # Her test için bağımsız bir tarayıcı oturumu oluştur.
        options = webdriver.ChromeOptions()

        # Varsayılan olarak tarayıcı penceresi açılmadan testleri çalıştır.
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")

        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")

        # Farklı çalışma ortamları için isteğe bağlı Chrome ayarları.
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")

        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]

        # Belirtilmişse özel ChromeDriver yolunu kullan.
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )

        self.browser = webdriver.Chrome(service=service, options=options)

        # Sayfa ve eleman yüklemeleri için bekleme sürelerini belirle.
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)

        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        # Test tamamlandığında tarayıcıyı kapatarak kaynakları serbest bırak.
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page(self):
        """S1: Başlangıç ekranının doğru şekilde gösterildiğini kontrol eder."""

        self.browser.get(self.base_url + "/")

        heading = self.browser.find_element(By.TAG_NAME, "h1")
        self.assertEqual(heading.text, "Öğrenci Sorgulama")

        # Giriş alanının ortak arayüz kurallarına uygunluğunu kontrol et.
        student_input = self.browser.find_element(By.ID, "student-no")
        self.assertTrue(student_input.is_displayed())
        self.assertEqual(student_input.get_attribute("name"), "student_no")
        self.assertEqual(student_input.get_attribute("type"), "text")
        self.assertIsNone(student_input.get_dom_attribute("required"))

        # Formun GET yöntemiyle çalıştığını doğrula.
        form = student_input.find_element(By.XPATH, "./ancestor::form")
        self.assertEqual(form.get_attribute("method").lower(), "get")

        button = self.browser.find_element(By.ID, "search-button")
        self.assertTrue(button.is_displayed())

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")

        # Henüz sorgu yapılmadığı için sonuç kartı bulunmamalı.
        results = self.browser.find_elements(By.ID, "student-result")
        self.assertEqual(len(results), 0)

    def test_s2_successful_search(self):
        """S2: Geçerli öğrenci numarasıyla doğru sonucun gösterildiğini kontrol eder."""

        self.browser.get(self.base_url + "/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.send_keys("20260001")

        self.browser.find_element(By.ID, "search-button").click()

        # Sorgu sonrasında sonuç kartı görünür olana kadar bekle.
        result = self.wait.until(
            EC.visibility_of_element_located((By.ID, "student-result"))
        )
        self.assertTrue(result.is_displayed())

        student_no = self.browser.find_element(By.ID, "result-student-no")
        full_name = self.browser.find_element(By.ID, "result-full-name")
        message = self.browser.find_element(By.ID, "search-message")

        # Gösterilen öğrenci bilgilerinin ve başarı mesajının doğruluğunu kontrol et.
        self.assertEqual(student_no.text, "20260001")
        self.assertEqual(full_name.text, "Ada Deniz")
        self.assertEqual(message.text, "Öğrenci bulundu.")

    def test_s4_student_not_found(self):
        """S4: Kayıtlı olmayan öğrenci numarasının sonucunu kontrol eder."""

        self.browser.get(self.base_url + "/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.send_keys("99999999")

        self.browser.find_element(By.ID, "search-button").click()

        # Başarısız sorgu mesajı gösterilene kadar bekle.
        message = self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"), "Öğrenci bulunamadı."
            )
        )
        self.assertTrue(message)

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulunamadı.")

        # Öğrenci bulunamadığında sonuç kartı DOM içerisinde bulunmamalı.
        results = self.browser.find_elements(By.ID, "student-result")
        self.assertEqual(len(results), 0)

    def test_s7_consecutive_searches(self):
        """S7: Aynı tarayıcı oturumunda ardışık sorgulamaları kontrol eder."""

        self.browser.get(self.base_url + "/")

        def search(student_no):
            # Her sorguda önceki numarayı temizle ve yeni numarayı gir.
            student_input = self.browser.find_element(By.ID, "student-no")
            student_input.clear()
            student_input.send_keys(student_no)

            # Eski sayfayı işaretle; yeni sayfa yüklenince bu işaret kaybolur.
            self.browser.execute_script("window.s7_old_page = true;")
            self.browser.find_element(By.ID, "search-button").click()

            # Önceki sayfanın değil, yeni sorgu sonucunun kontrol edilmesini sağla.
            self.wait.until(
                lambda driver: driver.execute_script(
                    "return window.s7_old_page !== true"
                    " && document.readyState === 'complete';"
                )
            )

            # URL'nin yeni öğrenci numarasını içerdiğini doğrula.
            self.wait.until(EC.url_contains("student_no=" + student_no))

        # 1. sorgu: Ada Deniz'in bilgilerinin doğru gösterilmesi.
        search("20260001")
        self.wait.until(
            EC.text_to_be_present_in_element((By.ID, "result-full-name"), "Ada Deniz")
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ada Deniz"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260001"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu."
        )

        # 2. sorgu: Ege Kaya'nın bilgilerinin doğru gösterilmesi.
        search("20260002")
        self.wait.until(
            EC.text_to_be_present_in_element((By.ID, "result-full-name"), "Ege Kaya")
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-full-name").text, "Ege Kaya"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "result-student-no").text, "20260002"
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text, "Öğrenci bulundu."
        )

        # Önceki öğrencinin bilgilerinin sonuç kartında kalmadığını doğrula.
        result_text = self.browser.find_element(By.ID, "student-result").text
        self.assertNotIn("Ada Deniz", result_text)
        self.assertNotIn("20260001", result_text)

        # 3. sorgu: Kayıtlı olmayan bir öğrenci numarasının aranması.
        search("99999999")
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"), "Öğrenci bulunamadı."
            )
        )
        self.assertEqual(
            self.browser.find_element(By.ID, "search-message").text,
            "Öğrenci bulunamadı.",
        )

        # Başarısız sorgudan sonra eski sonuç kartı ve bilgileri DOM'dan kaldırılmalı.
        self.assertEqual(len(self.browser.find_elements(By.ID, "student-result")), 0)
        self.assertEqual(len(self.browser.find_elements(By.ID, "result-full-name")), 0)
        self.assertEqual(len(self.browser.find_elements(By.ID, "result-student-no")), 0)
