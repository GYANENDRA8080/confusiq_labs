#!/usr/bin/env python
"""
manage.py - Django ka command line utility.

Default settings module 'dev' set hai taake local par bina kuch configure
kiye seedha 'python manage.py runserver' chal jaye.
Production me deploy karte waqt env variable set kar dena:
    DJANGO_SETTINGS_MODULE=config.settings.prod
"""
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django import nahi ho paya. Kya aapne virtual environment "
            "activate kiya hai aur requirements.txt install ki hai?\n"
            "  python -m venv venv\n"
            "  source venv/bin/activate   (Windows: venv\\Scripts\\activate)\n"
            "  pip install -r requirements.txt"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
