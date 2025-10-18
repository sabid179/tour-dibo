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

class CookiePolicyView(TemplateView):
    template_name = 'cookie-policy.html'
    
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


# Test Views for Login/Logout (for development only)
class TestLoginView(View):
    """Temporary view to test login session - sets user_id = 1"""
    def get(self, request):
        # Set session for testing (user_id = 1)
        request.session['user_id'] = 1
        return HttpResponse(
            """
            <h1>Session Set Successfully!</h1>
            <p>user_id = 1 has been set in session.</p>
            <p><a href="/" style="color: blue;">Go to Homepage</a> to see logged in UI.</p>
            <p><a href="/test-logout/" style="color: red;">Logout</a></p>
            """
        )


class TestLogoutView(View):
    """Temporary view to clear session"""
    def get(self, request):
        # Clear the session
        if 'user_id' in request.session:
            del request.session['user_id']
        return HttpResponse(
            """
            <h1>Session Cleared!</h1>
            <p>You have been logged out.</p>
            <p><a href="/" style="color: blue;">Go to Homepage</a> to see logged out UI.</p>
            <p><a href="/test-login/" style="color: green;">Login Again</a></p>
            """
        )
