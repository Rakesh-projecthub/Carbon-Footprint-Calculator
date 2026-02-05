#!/usr/bin/env python
"""
Django management utility for administrative tasks.

USAGE:
- python manage.py migrate: Apply database migrations
- python manage.py runserver: Start development server
- python manage.py createsuperuser: Create admin user
"""

import os
import sys

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'carbonfootprint.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable?"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()
