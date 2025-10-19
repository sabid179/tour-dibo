from django.shortcuts import render
from django.views.generic import TemplateView

class ToursView(TemplateView):
    template_name = 'tours/tours.html'
    
    def get(self, request):
        role = None
        
        if hasattr(request, 'user_data') and request.user_data:
            role = request.user_data.get('role')
            
        if role == 'admin':
            base = 'admin/admin-dashboard-base.html'
        elif role == 'guide':
            base = 'guide/guide-dashboard-base.html'
        elif role == 'tourist':
            base = 'tourist/tourist-dashboard-base.html'
        else:
            base = 'base.html'
            
        return render(request, 'tours/tours.html', {'base_template': base})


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
    