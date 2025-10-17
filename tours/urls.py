from django.urls import path
from . import views

app_name = 'tours'

urlpatterns = [
    path('', views.ToursView.as_view(), name='tours'),
    path('recent-bookings/', views.RecentBookingsView.as_view(), name='recent-bookings'),
    path('create-new-tour/', views.CreateNewTourView.as_view(), name='create-new-tour'),
    path('tour/', views.TourView.as_view(), name='tour'),
    path('custom-package-request/', views.CustomPackageRequestView.as_view(), name='custom-package-request'),
    path('custom-package-review/', views.CustomPackageReviewView.as_view(), name='custom-package-review'),
]
