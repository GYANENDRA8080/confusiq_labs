"""
Har template me automatically available context variables.
Isse har view me alag se SITE_NAME pass karne ki zaroorat nahi.
"""
from django.conf import settings


def site_branding(request):
    return {
        "SITE_NAME": settings.SITE_NAME,
        "SITE_TAGLINE": settings.SITE_TAGLINE,
    }
