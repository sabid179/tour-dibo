from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.generic import TemplateView
from django.views import View

class HomepageView(TemplateView):
    template_name = 'index.html'


class AboutUsView(TemplateView):
    template_name = 'about_us.html'


class ContactView(TemplateView):
    template_name = 'contact.html'


class ProfileView(TemplateView):
    template_name = 'profile.html'


class PrivacyPolicyView(TemplateView):
    template_name = 'privacy-policy.html'


class TermsOfServiceView(TemplateView):
    template_name = 'terms-of-service.html'

    
class BookingPolicyView(TemplateView):
    template_name = 'booking-policy.html'


class Error404View(TemplateView):
    template_name = '404.html'


class CalendarView(TemplateView):
    template_name = 'calendar.html'
    
    
class WeatherInfoView(TemplateView):
    template_name = 'weather-info.html'


class ReportEmergencyView(TemplateView):
    template_name = 'report-emergency.html'


class MessagesListView(TemplateView):
    template_name = 'messages.html'


class NotificationsListView(TemplateView):
    template_name = 'notifications.html'
