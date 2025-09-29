from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomepageView.as_view(), name='homepage'),
    path('privacy-policy/', views.PrivacyPolicyView.as_view(), name='privacy-policy'),
    path('cookie-policy/', views.CookiePolicyView.as_view(), name='cookie-policy'),
    path('terms-of-service/', views.TermsOfServiceView.as_view(), name='terms-of-service'),
    path('tour-page/', views.TourPageView.as_view(), name='tour-page'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('booking-policy/', views.BookingPolicyView.as_view(), name='booking-policy'),
]
