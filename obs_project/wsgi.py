
"""Django projesinin WSGI yapılandırması."""

import os

from django.core.wsgi import get_wsgi_application


# Django'nun kullanacağı proje ayarlarını belirle.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "obs_project.settings")

# Web sunucusunun Django uygulamasına erişmesini sağla.
application = get_wsgi_application()
