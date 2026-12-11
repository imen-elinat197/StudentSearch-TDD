
"""Yerel ders çalışması için veritabanı gerektirmeyen Django ayarları."""

from pathlib import Path


# Projenin ana dizinini belirle.
BASE_DIR = Path(__file__).resolve().parent.parent

# Yalnızca yerel geliştirme ortamında kullanılan güvenlik ayarları.
SECRET_KEY = "odev3-yalnizca-yerel-gelistirme-icin"
DEBUG = True

# Yerel sunucu ve Django test istemcisi için izin verilen adresler.
ALLOWED_HOSTS = ["localhost", "127.0.0.1", "testserver"]

# Projede kullanılan öğrenci sorgulama uygulaması.
INSTALLED_APPS = ["students"]

# Ek ara katman işlemlerine ihtiyaç duyulmuyor.
MIDDLEWARE = []

# Projenin ana URL yapılandırması.
ROOT_URLCONF = "obs_project.urls"

# HTML şablonlarının uygulama dizinlerinden yüklenmesini sağlar.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {"context_processors": []},
    }
]

# Django uygulamasının WSGI giriş noktası.
WSGI_APPLICATION = "obs_project.wsgi.application"

# Öğrenci verileri sabit bir listede tutulduğu için veritabanı kullanılmaz.
DATABASES = {}

# Dil ve zaman dilimi ayarları.
LANGUAGE_CODE = "tr-tr"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True
