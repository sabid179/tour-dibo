from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.TouristDashboard.as_view(), name='tourist-dashboard'),
]