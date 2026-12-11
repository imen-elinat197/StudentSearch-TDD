
# StudentSearch-TDD — Öğrenci Sorgulama Sistemi

## 1. Proje Hakkında

Bu proje, Yazılım Test ve Doğrulama Teknolojileri dersi kapsamında
Test Driven Development (TDD) yaklaşımı kullanılarak geliştirilmiştir.

Uygulama, girilen öğrenci numarasına göre öğrenci bilgilerini sorgular.
Öğrenci bulunduğunda ad, soyad ve öğrenci numarası gösterilir.
Öğrenci bulunamadığında kullanıcıya uygun bir mesaj verilir.

Projede dört kurgusal öğrenci kaydı bulunmaktadır.
Veritabanı veya kullanıcı giriş sistemi kullanılmamaktadır.

GitHub: https://github.com/imen-elinat197/StudentSearch-TDD

## 2. Kullanılan Teknolojiler

- Python 3.12
- Django
- pytest
- pytest-django
- Selenium
- HTML ve CSS
- Git ve GitHub

## 3. Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| `manage.py` | Django yönetim komutları |
| `obs_project/` | Django proje ayarları ve URL yapılandırması |
| `student_data.py` | Kurgusal öğrenci kayıtları |
| `student_search.py` | Öğrenci arama fonksiyonu |
| `students/views.py` | Sorguların ve sonuç mesajlarının yönetimi |
| `students/templates/students/search.html` | Öğrenci sorgulama arayüzü |
| `tests/test_student_search.py` | Birim testleri |
| `tests/test_views.py` | Django web testleri |
| `tests/test_functional.py` | Selenium tarayıcı testleri |
| `pytest.ini` | Test yapılandırması |
| `requirements.txt` | Proje bağımlılıkları |

## 4. Kurulum

Önerilen Python sürümü 3.12'dir.
Aşağıdaki komutlar proje ana dizininde çalıştırılmalıdır.

Projeyi GitHub üzerinden indirmek için:

```bash
git clone https://github.com/imen-elinat197/StudentSearch-TDD.git
cd StudentSearch-TDD
```

Proje ZIP dosyasından açılmışsa klonlama adımı gerekli değildir.

Sanal ortam oluşturulur:

```bash
python -m venv .venv
```

macOS ve Linux için sanal ortam etkinleştirilir:

```bash
source .venv/bin/activate
```

Windows PowerShell için:

```powershell
.venv\Scripts\Activate.ps1
```

Gerekli bağımlılıklar yüklenir:

```bash
python -m pip install -r requirements.txt
```

Django yapılandırması kontrol edilir:

```bash
python manage.py check
```

## 5. Uygulamanın Çalıştırılması

```bash
python manage.py runserver 127.0.0.1:8000
```

Uygulamaya aşağıdaki adresten erişilebilir:

http://127.0.0.1:8000/

### Öğrenci Kayıtları

| Öğrenci Numarası | Ad Soyad |
|---|---|
| 20260001 | Ada Deniz |
| 20260002 | Ege Kaya |
| 20260003 | İpek Şen |
| 02026004 | Oğuz Eren |

Öğrenci numaraları metin olarak saklanır.
Bu sayede numaranın başındaki sıfır korunur.

## 6. Test Senaryoları

| Senaryo | Beklenen Davranış | Test Düzeyi |
|---|---|---|
| S1 | Başlangıç ekranı, form ve yönlendirme mesajı gösterilir. Sonuç kartı bulunmaz. | Web, Selenium |
| S2 | 20260001 numarası ile Ada Deniz bulunur. | Birim, Web, Selenium |
| S3 | 20260002 numarası ile Ege Kaya bulunur. | Birim, Web |
| S4 | 99999999 numarası bulunamaz. Sonuç kartı gösterilmez. | Birim, Web, Selenium |
| S5 | 2026 gibi kısmi numaralar eşleşmez. | Birim |
| S6 | Boş sorguda öğrenci numarası girilmesi istenir. | Birim, Web |
| S7 | Aynı tarayıcı oturumundaki ardışık sorgularda sonuçlar doğru şekilde güncellenir. | Selenium |
| S8 | Arama işlemleri öğrenci verilerini ve kayıt sırasını değiştirmez. | Birim |
| E1 | Öğrenci numarasının başındaki ve sonundaki boşluklar temizlenir. | Birim, Web |

## 7. Ek Senaryo (E1) — Boşluk Toleransı

Kullanıcının öğrenci numarasının başına veya sonuna yanlışlıkla
eklediği boşluklar `strip()` metodu ile temizlenir.

Numaranın içerisindeki boşluklar temizlenmez.
Tam eşleşme kuralı ve numaranın başındaki sıfır korunur.

| Girdi | Beklenen Sonuç |
|---|---|
| `" 20260001 "` | Ada Deniz |
| `" 20260002 "` | Ege Kaya |
| `" 02026004 "` | Oğuz Eren |
| `"   "` | Öğrenci numarası giriniz. |
| `"2026 0001"` | Eşleşme bulunamaz. |

Bu senaryo için 5 birim testi ve 3 web testi yazılmıştır.

## 8. Testlerin Çalıştırılması

### Birim ve Web Testleri

Tarayıcı açmadan birim ve web testlerini çalıştırmak için:

```bash
python -m pytest -m "not browser" -v
```

Beklenen sonuç: 22 başarılı test.

### Selenium ve Tüm Testler

Selenium testleri için Chrome veya Chromium gereklidir.
İlk sürücü kurulumunda internet bağlantısı gerekebilir.

İki ayrı terminal kullanılmalı ve her iki terminalde de
sanal ortam etkinleştirilmelidir.

Terminal 1 — Django sunucusu:

```bash
python manage.py runserver 127.0.0.1:8000
```

Terminal 2 — Tüm testler:

```bash
python -m pytest -v
```

Yalnızca Selenium testlerini çalıştırmak için:

```bash
python -m pytest -m browser -v
```

Selenium testleri varsayılan olarak tarayıcı penceresi açılmadan çalışır.

Tarayıcıyı görünür şekilde çalıştırmak için macOS/Linux:

```bash
HEADLESS=0 python -m pytest -m browser -v
```

Windows PowerShell:

```powershell
$env:HEADLESS="0"
python -m pytest -m browser -v
Remove-Item Env:HEADLESS
```

Yalnızca E1 testlerini çalıştırmak için:

```bash
python -m pytest -k e1 -v
```

## 9. Test Sonuçları

| Test Türü | Test Sayısı | Başarılı | Başarısız |
|---|---:|---:|---:|
| Birim Testleri | 11 | 11 | 0 |
| Django Web Testleri | 11 | 11 | 0 |
| Selenium Testleri | 4 | 4 | 0 |
| Toplam | 26 | 26 | 0 |

11 Aralık 2026 tarihinde gerçekleştirilen toplu test
çalıştırmasında 26 testin tamamı başarıyla geçmiştir.

## 10. TDD Geliştirme Süreci

Projenin geliştirilmesinde RED-GREEN yaklaşımı kullanılmıştır.

- RED: Beklenen davranış için test yazılır ve başarısız sonuç incelenir.
- GREEN: Testi başarılı hale getiren uygulama kodu geliştirilir.
- REFACTOR: Davranış değiştirilmeden kodun okunabilirliği iyileştirilir.

Mevcut uygulama kodunun zaten karşıladığı senaryolarda
gereksiz uygulama değişikliği yapılmadan testler eklenmiştir.

Grup üyeleri farklı senaryolar üzerinde çalışmış ve katkılarını
GitHub üzerinden paylaşmıştır. Geliştirme commitleri ve Pull
Request kayıtları proje deposunda bulunmaktadır.
