from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class ToursView(TemplateView):
    template_name = 'tours/tours.html'

class RecentBookingsView(TemplateView):
    template_name = 'tours/recent-bookings.html'

class CreateNewTourView(TemplateView):
    template_name = 'tours/create-new-tour.html'

class TourView(TemplateView):
    template_name = 'tours/tour.html'
    
class CustomPackageRequestView(TemplateView):
    template_name = 'tours/custom-package-request.html'
    
class CustomPackageReviewView(TemplateView):
    template_name = 'tours/custom-package-review.html'