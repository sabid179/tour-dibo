from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomepageView.as_view(), name='homepage'),
    path('about/', views.AboutUsView.as_view(), name='about-us'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('privacy-policy/', views.PrivacyPolicyView.as_view(), name='privacy-policy'),
    path('terms-of-service/', views.TermsOfServiceView.as_view(), name='terms-of-service'),
    path('booking-policy/', views.BookingPolicyView.as_view(), name='booking-policy'),
    path('404/', views.Error404View.as_view(), name='404'),
    path('calendar/', views.CalendarView.as_view(), name='calendar'),
    path('weather-info/', views.WeatherInfoView.as_view(), name='weather-info'),
    path('report-emergency/', views.ReportEmergencyView.as_view(), name='report-emergency'),

    # Test URLs (for development only)
    path('test-login/', views.TestLoginView.as_view(), name='test-login'),
    path('test-logout/', views.TestLogoutView.as_view(), name='test-logout'),
]
