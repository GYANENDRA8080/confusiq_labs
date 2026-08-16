"""
DEVELOPMENT SETTINGS
=====================
Local machine par kaam karne ke liye. Yeh manage.py ka DEFAULT hai, isliye
'python manage.py runserver' seedha isi file ko use karega.

Yaha DEBUG=True hai aur database SQLite hai (koi extra setup nahi chahiye).
"""

from .base import *  # noqa
from decouple import config

DEBUG = True

ALLOWED_HOSTS = ["*"]  # local dev me sab allow, prod me strict karna

# SQLite - koi installation ki zaroorat nahi, file 'db.sqlite3' apne aap ban jayegi
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# Development me email console par print ho jaayegi (real email nahi jayegi)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Dev me sab origins se CORS allow (widget/chatbot test karne me aasani)
CORS_ALLOW_ALL_ORIGINS = True

INTERNAL_IPS = ["127.0.0.1"]
