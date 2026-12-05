"""Selenium yaşam döngüsü çatısı; henüz test metodu yoktur.

İlk tarayıcı testinizi bu sınıfa test_ ile başlayan bir metot olarak ekleyiniz.
Metot yalnızca self alır; pytest fixture parametresi eklemeyiniz.
Sunucuyu ayrı terminalde başlatınız. pytest sunucuyu kendiliğinden açmaz.
"""
import os
import unittest

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait


@pytest.mark.browser
class StudentSearchFunctionalTests(unittest.TestCase):
    def setUp(self):
        options = webdriver.ChromeOptions()
        if os.environ.get("HEADLESS", "1") == "1":
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1280,900")
        options.add_argument("--disable-dev-shm-usage")
        if os.environ.get("CHROME_NO_SANDBOX") == "1":
            options.add_argument("--no-sandbox")
        if os.environ.get("CHROME_BINARY"):
            options.binary_location = os.environ["CHROME_BINARY"]
        service = (
            Service(executable_path=os.environ["CHROMEDRIVER"])
            if os.environ.get("CHROMEDRIVER")
            else Service()
        )
        self.browser = webdriver.Chrome(service=service, options=options)
        self.browser.set_page_load_timeout(10)
        self.wait = WebDriverWait(self.browser, 5)
        self.base_url = os.environ.get("BASE_URL", "http://127.0.0.1:8000")

    def tearDown(self):
        if hasattr(self, "browser"):
            self.browser.quit()

    def test_s1_initial_page(self):
        self.browser.get(self.base_url + "/")

        heading = self.browser.find_element(By.TAG_NAME, "h1")
        self.assertEqual(heading.text, "Öğrenci Sorgulama")

        student_input = self.browser.find_element(By.ID, "student-no")
        self.assertTrue(student_input.is_displayed())
        self.assertEqual(student_input.get_attribute("name"), "student_no")
        self.assertEqual(student_input.get_attribute("type"), "text")
        self.assertIsNone(student_input.get_dom_attribute("required"))

        form = student_input.find_element(By.XPATH, "./ancestor::form")
        self.assertEqual(form.get_attribute("method").lower(), "get")

        button = self.browser.find_element(By.ID, "search-button")
        self.assertTrue(button.is_displayed())

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci numarası giriniz.")

        results = self.browser.find_elements(By.ID, "student-result")
        self.assertEqual(len(results), 0)
    def test_s2_successful_search(self):
        self.browser.get(self.base_url + "/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.send_keys("20260001")

        self.browser.find_element(By.ID, "search-button").click()

        result = self.wait.until(
    EC.visibility_of_element_located((By.ID, "student-result"))
)
        self.assertTrue(result.is_displayed())

        student_no = self.browser.find_element(By.ID, "result-student-no")
        full_name = self.browser.find_element(By.ID, "result-full-name")
        message = self.browser.find_element(By.ID, "search-message")

        self.assertEqual(student_no.text, "20260001")
        self.assertEqual(full_name.text, "Ada Deniz")
        self.assertEqual(message.text, "Öğrenci bulundu.")
    def test_s4_student_not_found(self):
        self.browser.get(self.base_url + "/")

        student_input = self.browser.find_element(By.ID, "student-no")
        student_input.send_keys("99999999")

        self.browser.find_element(By.ID, "search-button").click()

        message = self.wait.until(
            EC.text_to_be_present_in_element(
                (By.ID, "search-message"), "Öğrenci bulunamadı."
            )
        )
        self.assertTrue(message)

        message = self.browser.find_element(By.ID, "search-message")
        self.assertEqual(message.text, "Öğrenci bulunamadı.")

        results = self.browser.find_elements(By.ID, "student-result")
        self.assertEqual(len(results), 0)

    def test_s7_consecutive_searches(self):
        self.browser.get(self.base_url + "/")

        def search(student_no):
            student_input = self.browser.find_element(By.ID, "student-no")
            student_input.clear()
            student_input.send_keys(student_no)
            # Eski sayfaya işaret koy; yeni sayfa yüklenince bu işaret kaybolur.
            self.browser.execute_script("window.s7_old_page = true;")
            self.browser.find_element(By.ID, "search-button").click()
            self.wait.until(
                lambda driver: driver.execute_script(
                    "return window.s7_old_page !== true"
                    " && document.readyState === 'complete';"
                )
            )
            self.wait.until(EC.url_contains("student_no=" + student_no))

        # 1. sorgu: Ada Deniz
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

        # 2. sorgu: Ege Kaya; önceki öğrenci kartta kalmamalı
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
        result_text = self.browser.find_element(By.ID, "student-result").text
        self.assertNotIn("Ada Deniz", result_text)
        self.assertNotIn("20260001", result_text)

        # 3. sorgu: bulunamadı; sonuç kartı DOM'dan kalkmalı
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
        self.assertEqual(len(self.browser.find_elements(By.ID, "student-result")), 0)
        self.assertEqual(len(self.browser.find_elements(By.ID, "result-full-name")), 0)
        self.assertEqual(len(self.browser.find_elements(By.ID, "result-student-no")), 0)
