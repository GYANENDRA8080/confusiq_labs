"""
CORE VIEWS
===========
Yeh saare FUNCTION-BASED views hain (jaisa aapne bola tha). Naya page
banane ke liye bas ek naya function likho aur urls.py me register karo.
"""

from django.shortcuts import render
from django.utils import timezone
from .models import Announcement, RoadmapModule


def home(request):
    """
    Homepage: hero section + admin-driven roadmap cards.
    """
    context = {
        "roadmap_modules": RoadmapModule.objects.all(),
    }
    return render(request, "core/home.html", context)


def dashboard(request):
    """
    Simple dashboard demo — active announcements dikhata hai.
    Future me yahi page real data (health stats, funding summary,
    learning progress) dikhane ka "home base" ban sakta hai.
    """
    context = {
        "announcements": Announcement.objects.filter(is_active=True),
    }
    return render(request, "core/dashboard.html", context)


def htmx_clock(request):
    """
    HTMX DEMO ENDPOINT.
    Homepage par ek button hai "Server Time Refresh Karo" — woh is view ko
    htmx ke through call karta hai aur POORA PAGE reload kiye bina sirf
    time wala chhota sa HTML fragment badal jaata hai.

    Isi pattern ko aage badi cheezon ke liye use karna, jaise:
      - Excel upload ka progress dikhana
      - Chatbot ka reply live dikhana
      - Dashboard ke charts ko refresh karna
    """
    context = {"server_time": timezone.localtime()}
    return render(request, "core/partials/clock_fragment.html", context)
