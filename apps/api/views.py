"""
API VIEWS
==========
Do tarike se API views likhne ka DEMO diya gaya hai, aage jo bhi style
pasand aaye wahi consistently use karna:

1) FUNCTION-BASED  -> @api_view decorator (health_check)
2) CLASS-BASED      -> ModelViewSet (AnnouncementViewSet) — CRUD automatically
                        milta hai (list/create/retrieve/update/delete), aur
                        router se urls bhi apne aap ban jaate hain.
"""

from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from apps.core.models import Announcement, RoadmapModule
from .serializers import AnnouncementSerializer, RoadmapModuleSerializer


@api_view(["GET"])
def health_check(request):
    """
    Simple function-based endpoint -> GET /api/health/
    Deployment check karne, ya future me chatbot/frontend se "backend
    zinda hai ya nahi" test karne ke liye useful.
    """
    return Response({"status": "ok", "project": "ConfusIQ Labs"})


class AnnouncementViewSet(viewsets.ModelViewSet):
    """
    Full CRUD REST API -> /api/announcements/
    """
    queryset = Announcement.objects.all()
    serializer_class = AnnouncementSerializer


class RoadmapModuleViewSet(viewsets.ModelViewSet):
    """
    Full CRUD REST API -> /api/roadmap/
    """
    queryset = RoadmapModule.objects.all()
    serializer_class = RoadmapModuleSerializer
