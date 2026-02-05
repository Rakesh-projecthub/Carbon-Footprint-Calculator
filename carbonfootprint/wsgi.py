"""
WSGI config for Carbon Footprint Calculator project.

WSGI is the standard interface between Django and web servers.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carbonfootprint.settings')

application = get_wsgi_application()
