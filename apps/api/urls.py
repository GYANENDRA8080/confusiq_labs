"""
API APP URLS
=============
Saare REST endpoints yaha register hote hain. Naya app ka API add karna ho:
    router.register("your-thing", YourThingViewSet, basename="your-thing")
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = "api"

router = DefaultRouter()
router.register("announcements", views.AnnouncementViewSet, basename="announcement")
router.register("roadmap", views.RoadmapModuleViewSet, basename="roadmap")

urlpatterns = [
    path("health/", views.health_check, name="health_check"),
    path("", include(router.urls)),

    # -------------------------------------------------------------------
    # FUTURE API ENDPOINTS (reference ke liye, abhi app hi nahi bane)
    # -------------------------------------------------------------------
    # router.register("health-datasets", HealthDatasetViewSet)
    # router.register("courses",         CourseViewSet)
    # router.register("funders",         FunderViewSet)
    # path("chatbot/ask/", chatbot_views.ask, name="chatbot_ask"),
]
