"""
BASE SETTINGS
=============
Yeh file un settings ke liye hai jo dev aur prod dono me SAME rehti hain.
Environment-specific cheezein (DEBUG, DATABASE, ALLOWED_HOSTS) dev.py aur
prod.py me jaake overwrite hoti hain — is file ko directly kabhi mat use
karo (manage.py already dev.py point karta hai).
"""

from pathlib import Path
from decouple import config, Csv

# ---------------------------------------------------------------------------
# PATHS
# ---------------------------------------------------------------------------
# BASE_DIR = project ka root folder (jaha manage.py hai)
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# ---------------------------------------------------------------------------
# SECURITY
# ---------------------------------------------------------------------------
# SECRET_KEY .env file se aayegi. .env.example ko copy karke .env banao.
SECRET_KEY = config("SECRET_KEY", default="django-insecure-change-me-in-env-file")

# ---------------------------------------------------------------------------
# APPLICATION DEFINITION
# ---------------------------------------------------------------------------
DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = [
    "rest_framework",       # Django REST Framework - APIs ke liye
    "django_htmx",          # htmx requests detect karne ke liye (request.htmx)
    "corsheaders",          # future me alag frontend/chatbot widget se API call allow karne ke liye
]

# -----------------------------------------------------------------
# LOCAL APPS (ConfusIQ Labs ke apne apps)
# -----------------------------------------------------------------
# 'core'  -> homepage, dashboard, shared/base templates, common models
# 'api'   -> saare REST API endpoints (DRF) yaha se expose honge
#
# NAYA APP ADD KARNE KA TARIKA (jab aage koi module add karna ho):
#   1) Terminal me run karo:
#        python manage.py startapp <app_name> apps/<app_name>
#   2. apps/<app_name>/apps.py me 'name' ko "apps.<app_name>" set karo.
#   3. Neeche LOCAL_APPS list me "apps.<app_name>" add karo.
#   4. config/urls.py me uska urls.py include karo (FUTURE APPS section dekho).
#
# Isi tarike se yeh sab future modules add honge (abhi sirf reference/plan
# ke liye comment kiya hua hai, koi bhi app abhi nahi bana):
#   "apps.health_data",   # Public health data analysis + Excel/lat-lon import
#   "apps.learning",      # Learning content / courses
#   "apps.funding",       # Funding agency data
#   "apps.chatbot",       # AI chatbot integration
LOCAL_APPS = [
    "apps.core",
    "apps.api",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",   # static files (prod me bhi bina nginx ke serve ho jayengi)
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",        # CORS jitni jaldi ho utna upar honi chahiye
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django_htmx.middleware.HtmxMiddleware",        # yeh request.htmx property enable karti hai
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        # Project-level shared templates (base.html, navbar, footer, etc.)
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,   # har app ke andar bhi templates/ folder dhoonda jayega
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.core.context_processors.site_branding",  # SITE_NAME/SITE_TAGLINE har template me available
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# ---------------------------------------------------------------------------
# PASSWORD VALIDATION
# ---------------------------------------------------------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ---------------------------------------------------------------------------
# INTERNATIONALIZATION
# ---------------------------------------------------------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"   # India ke hisaab se; chaho to change kar sakte ho
USE_I18N = True
USE_TZ = True

# ---------------------------------------------------------------------------
# STATIC & MEDIA FILES
# ---------------------------------------------------------------------------
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"   # collectstatic yaha dump karega (prod)
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"   # user-uploaded files (future: Excel sheets, reports, etc.)

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ---------------------------------------------------------------------------
# DJANGO REST FRAMEWORK
# ---------------------------------------------------------------------------
REST_FRAMEWORK = {
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",   # abhi sabke liye open hai; future me IsAuthenticated karna
    ],
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
        "rest_framework.renderers.BrowsableAPIRenderer",  # /api/ ko browser me khoobsurat dikhata hai
    ],
}

# ---------------------------------------------------------------------------
# CORS (future frontend / chatbot widget / mobile app ke liye)
# ---------------------------------------------------------------------------
CORS_ALLOWED_ORIGINS = config(
    "CORS_ALLOWED_ORIGINS", default="", cast=Csv()
)

# ---------------------------------------------------------------------------
# BRAND / SITE INFO (templates me {{ SITE_NAME }} jaise use hoga)
# ---------------------------------------------------------------------------
SITE_NAME = "ConfusIQ Labs"
SITE_TAGLINE = "From Confusion to Clarity"
