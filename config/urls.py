"""
PROJECT-LEVEL URLS
====================
Yeh "master" urls.py hai. Isme sirf INCLUDE hote hain — actual routes
har app ke apne urls.py me define hote hain. Isse project bada hone par
bhi yeh file chhoti aur saaf rehti hai.

STRUCTURE:
    /admin/           -> Django admin
    /                  -> apps.core (homepage, dashboard)
    /api/              -> apps.api  (saare DRF REST endpoints, ek jagah)
    /api/docs/         -> Browsable API root (DRF khud provide karta hai)

NAYA APP KA URL ADD KARNA HO TOH:
    1) settings/base.py ke LOCAL_APPS me app add karo.
    2) apps/<app_name>/urls.py banao (app_name = "<app_name>" set karke).
    3) neeche 'FUTURE APPS' section me ek line uncomment/add karo.
Isse project setup ka URL (yeh file) aur naye feature ka URL (app ka apna
urls.py) hamesha alag-alag rehte hain — kabhi milte nahi.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Admin branding (see apps/core/apps.py ready() ke bajaye yaha simple rakha)
admin.site.site_header = f"{settings.SITE_NAME} Admin"
admin.site.site_title = f"{settings.SITE_NAME} Admin Portal"
admin.site.index_title = "Welcome to ConfusIQ Labs Administration"

urlpatterns = [
    path("admin/", admin.site.urls),

    # Core app: homepage, dashboard, static pages
    path("", include("apps.core.urls")),

    # Sab REST API endpoints ek hi prefix ke neeche
    path("api/", include("apps.api.urls")),

    # -------------------------------------------------------------------
    # FUTURE APPS (abhi koi app nahi bana, sirf pattern reference ke liye)
    # -------------------------------------------------------------------
    # path("health-data/", include("apps.health_data.urls")),
    # path("learning/",    include("apps.learning.urls")),
    # path("funding/",     include("apps.funding.urls")),
    # path("chatbot/",     include("apps.chatbot.urls")),
]

# Development me media files (uploaded excel/images) serve karne ke liye
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    # Django Debug Toolbar chahiye ho to yaha add kar sakte ho (optional)
    # import debug_toolbar
    # urlpatterns += [path("__debug__/", include(debug_toolbar.urls))]
