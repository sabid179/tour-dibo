from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.TouristDashboardView.as_view(), name='tourist-dashboard'),
    path('calendar/', views.TouristCalendarView.as_view(), name='tourist-calendar'),
    path('messages/', views.TouristMessagesView.as_view(), name='tourist-messages'),
    path('notifications/', views.TouristNotificationsView.as_view(), name='tourist-notifications'),
    path('top-contributors/', views.TopContributorsView.as_view(), name='top-contributors'),
]