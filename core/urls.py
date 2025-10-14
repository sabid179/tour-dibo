from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomepageView.as_view(), name='homepage'),
    path('about/', views.AboutUsView.as_view(), name='about-us'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('privacy-policy/', views.PrivacyPolicyView.as_view(), name='privacy-policy'),
    path('terms-of-service/', views.TermsOfServiceView.as_view(), name='terms-of-service'),
    path('cookie-policy/', views.CookiePolicyView.as_view(), name='cookie-policy'),
    path('booking-policy/', views.BookingPolicyView.as_view(), name='booking-policy'),
    path('refunds/', views.RefundsView.as_view(), name='refunds'),
]
