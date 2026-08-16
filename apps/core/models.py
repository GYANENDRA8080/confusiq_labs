"""
CORE MODELS
============
Yeh app ke sirf DO demo models hain — inka kaam sirf yeh dikhana hai ki
Django admin se data kaise register/manage hota hai, aur ek model se
homepage dynamically kaise update hoti hai.

Jab aap naya feature app (health_data, learning, funding, chatbot) banayenge,
apne real models wahi app ke apne models.py me likhna — isi file me
sab kuch mat daalna, warna 'core' app bahut bhaari ho jayega.
"""

from django.db import models


class Announcement(models.Model):
    """
    Simple example model: Admin se koi bhi announcement/notice add kar sakta
    hai jo dashboard par dikhega. Isko as-a-template use karo naye models
    banane ke liye (fields, Meta, __str__ ka pattern yahi rahega).
    """

    title = models.CharField(max_length=200)
    message = models.TextField()
    is_active = models.BooleanField(
        default=True, help_text="Uncheck karo agar yeh dashboard par dikhana band karna ho"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class RoadmapModule(models.Model):
    """
    Homepage par jo "Coming Soon / Roadmap" cards dikhte hain (Public Health
    Data Analysis, Learning Content, Funding Agency, AI Chatbot, waghera),
    woh yaha se, Django Admin ke through, control hote hain — code chhue
    bina hi naya card add/edit/remove kar sakte ho.
    """

    class Status(models.TextChoices):
        PLANNED = "planned", "Planned"
        IN_PROGRESS = "in_progress", "In Progress"
        LIVE = "live", "Live"

    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    # Emoji ya short icon code, e.g. "🩺", "📊", "💰", "🤖"
    icon = models.CharField(max_length=10, blank=True, default="🧩")
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PLANNED
    )
    # App ban jaane ke baad iska URL yaha daal sakte ho (optional)
    link = models.URLField(blank=True)
    order = models.PositiveIntegerField(
        default=0, help_text="Chhota number pehle dikhega"
    )

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name
