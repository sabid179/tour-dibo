from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class AdminDashboardView(TemplateView):
    template_name = 'admin/dashboard.html'

class UserRoleManagementView(TemplateView):
    template_name = 'admin/user-role-management.html'

class BanUsersView(TemplateView):
    template_name = 'admin/ban-users.html'
    
class ReportsAndComplaintsView(TemplateView):
    template_name = 'admin/reports-and-complaints.html'
    
class EmergencyReportsReviewView(TemplateView):
    template_name = 'admin/emergency-reports-review.html'