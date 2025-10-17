from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class TouristDashboardView(TemplateView):
    template_name = 'tourist/dashboard.html'

class TouristCalendarView(TemplateView):
    template_name = 'tourist/calendar.html'

class TouristMessagesView(TemplateView):
    template_name = 'tourist/messages.html'

class TouristNotificationsView(TemplateView):
    template_name = 'tourist/notifications.html'

class TopContributorsView(TemplateView):
    template_name = 'tourist/top-contributors.html'