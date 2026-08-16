"""
ASGI config for ConfusIQ Labs project.
Async servers (uvicorn/daphne) ke liye — future me websockets (live chatbot,
real-time dashboard) chahiye ho to yeh already ready hai.
"""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

application = get_asgi_application()
