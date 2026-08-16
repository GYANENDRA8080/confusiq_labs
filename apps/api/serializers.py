"""
API SERIALIZERS
=================
Serializer = model ke data ko JSON me convert karne (aur JSON se wapas
model me save karne) ka pul. Naya app banao to uske models ka serializer
bhi isi pattern me yaha ya us app ke andar 'serializers.py' me likhna.
"""

from rest_framework import serializers
from apps.core.models import Announcement, RoadmapModule


class AnnouncementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Announcement
        fields = ["id", "title", "message", "is_active", "created_at", "updated_at"]


class RoadmapModuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoadmapModule
        fields = ["id", "name", "description", "icon", "status", "link", "order"]
