from django.urls import path
from . import views

urlpatterns = [
    path('calendar/', views.GuideCalendarView.as_view(), name='calendar'),
    path('dashboard/', views.GuideDashboardView.as_view(), name='guide-dashboard'),
    path('emergencies/', views.GuideEmergenciesView.as_view(), name='emergencies'),
    path('messages/', views.GuideMessagesView.as_view(), name='messages'),
    path('tour_detail/', views.GuideTourDetailView.as_view(), name='tour_detail'),
    path('tours/', views.GuideToursView.as_view(), name='tours'),
    path('applicants/', views.GuideApplicantsView.as_view(), name='guide-applicants'),
]