from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.TouristDashboard.as_view(), name='tourist-dashboard'),
    path('calendar/', views.TouristCalendar.as_view(), name='tourist-calendar'),
    path('messages/', views.TouristMessages.as_view(), name='tourist-messages'),
    path('notifications/', views.TouristNotifications.as_view(), name='tourist-notifications'),
]