
"""Django yönetim komutlarının başlangıç noktası."""

import os
import sys


if __name__ == "__main__":
    # Django'nun kullanacağı proje ayarlarını belirle.
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "obs_project.settings")

    from django.core.management import execute_from_command_line

    # Terminalden gelen Django yönetim komutlarını çalıştır.
    execute_from_command_line(sys.argv)
