from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.TouristDashboardView.as_view(), name='tourist-dashboard'),
    path('calendar/', views.TouristCalendarView.as_view(), name='tourist-calendar'),
    path('messages/', views.TouristMessagesView.as_view(), name='tourist-messages'),
    path('notifications/', views.TouristNotificationsView.as_view(), name='tourist-notifications'),
    path('top-contributors/', views.TopContributorsView.as_view(), name='top-contributors'),
    path('request-for-support/', views.RequestForSupportView.as_view(), name='request-for-support'),
    path('my-tours/', views.TouristMyToursView.as_view(), name='tourist-my-tours'),
    path('wishlist/', views.TouristWishlistView.as_view(), name='tourist-wishlist'),
]