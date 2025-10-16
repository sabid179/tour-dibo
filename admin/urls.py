from django.urls import path
from . import views

urlpatterns = [
    # Admin URLs will be added here
    path('dashboard/', views.AdminDashboardView.as_view(), name='admin-dashboard'),
]