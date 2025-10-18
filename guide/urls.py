from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.GuideDashboardView.as_view(), name='guide-dashboard'),
    path('applicants/', views.GuideApplicantsView.as_view(), name='guide-applicants'),
    path('guide-list/', views.GuideListView.as_view(), name='guide-list'),
    path('guide-location/', views.GuideLocationView.as_view(), name='guide-location'),
    path('support-request-review/', views.SupportRequestReviewView.as_view(), name='support-request-review'),
    path('guide-tours/', views.GuideToursView.as_view(), name='guide-tours'),
    path('apply-for-guide/', views.ApplyForGuideView.as_view(), name='apply-for-guide'),
]