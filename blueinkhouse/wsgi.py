"""
WSGI config for blueinkhouse project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blueinkhouse.settings')

application = get_wsgi_application()
