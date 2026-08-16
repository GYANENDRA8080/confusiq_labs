"""
PRODUCTION SETTINGS
=====================
Deploy karte waqt env variable set karo:
    export DJANGO_SETTINGS_MODULE=config.settings.prod

Zaroori .env values (dekho .env.example):
    SECRET_KEY, DEBUG=False, ALLOWED_HOSTS, DATABASE_URL,
    CORS_ALLOWED_ORIGINS

NOTE: Yeh ek sensible starting point hai. Real production (server, domain,
HTTPS, Postgres) set karte waqt is file ko apni hosting ke hisaab se
adjust karna.
"""

from .base import *  # noqa
from decouple import config, Csv
import dj_database_url

DEBUG = config("DEBUG", default=False, cast=bool)

ALLOWED_HOSTS = config("ALLOWED_HOSTS", default="", cast=Csv())

# Postgres (ya koi bhi DATABASE_URL) — local dev me SQLite, prod me isse switch
DATABASES = {
    "default": dj_database_url.config(
        default=config("DATABASE_URL", default=f"sqlite:///{BASE_DIR / 'db.sqlite3'}")
    )
}

SECURE_SSL_REDIRECT = config("SECURE_SSL_REDIRECT", default=True, cast=bool)
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 60 * 60 * 24 * 7  # 1 week, badha sakte ho jab confident ho jao
SECURE_HSTS_INCLUDE_SUBDOMAINS = True

CORS_ALLOW_ALL_ORIGINS = False  # prod me sirf specific origins allow (base.py ka CORS_ALLOWED_ORIGINS use hoga)
