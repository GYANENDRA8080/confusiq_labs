"""
CORE APP URLS
==============
app_name namespace istemal hoga isliye templates me links hamesha
{% url 'core:home' %} jaise likhe jaate hain — isse do apps me kabhi
naam-clash (same url name) ka masla nahi hota.
"""

from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("htmx/clock/", views.htmx_clock, name="htmx_clock"),
]
