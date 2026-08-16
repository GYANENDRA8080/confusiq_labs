"""
CORE ADMIN
===========
Yaha models ko Django Admin me register karte hain. Jab naya app/model
banao, uske apne admin.py me isi tarah ka pattern follow karna:

    @admin.register(YourModel)
    class YourModelAdmin(admin.ModelAdmin):
        list_display = (...)
"""

from django.contrib import admin
from .models import Announcement, RoadmapModule


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "created_at", "updated_at")
    list_filter = ("is_active",)
    search_fields = ("title", "message")
    ordering = ("-created_at",)


@admin.register(RoadmapModule)
class RoadmapModuleAdmin(admin.ModelAdmin):
    list_display = ("order", "icon", "name", "status", "link")
    list_display_links = ("icon", "name")
    list_editable = ("order", "status")
    list_filter = ("status",)
    search_fields = ("name", "description")
    ordering = ("order", "name")
