"""
Main URL configuration for Carbon Footprint Calculator project.

PURPOSE:
- Include all app URLs
- Configure admin panel
- Serve media files (generated charts)
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('calculator.urls')),
]

# Serve media files (generated visualization images)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Admin customization
admin.site.site_header = 'Carbon Footprint Calculator Admin'
admin.site.site_title = 'Admin Panel'
admin.site.index_title = 'Welcome to Carbon Footprint Calculator Admin'
