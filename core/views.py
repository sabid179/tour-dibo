from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView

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

class RefundsView(TemplateView):
    template_name = 'refunds.html'

class Custom404View(TemplateView):
    template_name = '404.html'
    
    def get(self, request, *args, **kwargs):
        context = self.get_context_data(**kwargs)
        return self.render_to_response(context, status=404)
