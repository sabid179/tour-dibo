from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class TouristDashboard(TemplateView):
    template_name='tourist/dashboard.html'
    
class TouristCalendar(TemplateView):
    template_name = 'tourist/calendar.html'

class TouristMessages(TemplateView):
    template_name = 'tourist/messages.html'

class TouristNotifications(TemplateView):
    template_name = 'tourist/notifications.html'