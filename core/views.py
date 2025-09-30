from django.views import View
from django.shortcuts import render
from django.shortcuts import render
from django.http import HttpResponse
from .forms import ContactForm

class HomepageView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "index.html")

class PrivacyPolicyView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "privacy-policy.html")

class CookiePolicyView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "cookie-policy.html")

class TermsOfServiceView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "terms-of-service.html")

class TourPageView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "tour-page.html")
    
class ContactView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "contact.html")
class BookingPolicyView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "booking-policy.html")
def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Handle form (send email / save to DB)
            return HttpResponse("✅ Thank you! Your message has been sent.")
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})