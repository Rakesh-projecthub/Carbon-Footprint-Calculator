"""
URL routing for calculator app.

PURPOSE:
- Map URL patterns to views
- Provide clean, RESTful-style URLs
- Organize routes by functionality
"""

from django.urls import path
from . import views

urlpatterns = [
    # Authentication URLs
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Main functionality URLs
    path('dashboard/', views.dashboard, name='dashboard'),
    path('calculate/', views.carbon_form, name='carbon_form'),
    path('result/<int:pk>/', views.result, name='result'),
    path('visualize/<int:pk>/', views.visualize, name='visualize'),
    path('comparison/', views.comparison, name='comparison'),
    path('delete/<int:pk>/', views.delete_record, name='delete_record'),
    
    # Information URLs
    path('about-sdg/', views.about_sdg, name='about_sdg'),
]
