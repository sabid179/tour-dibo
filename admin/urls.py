from django.urls import path
from . import views

urlpatterns = [
    # Admin URLs will be added here
    path('dashboard/', views.AdminDashboardView.as_view(), name='admin-dashboard'),
    path('user-role-management/', views.UserRoleManagementView.as_view(), name='user-role-management'),
    path('ban-users/', views.BanUsersView.as_view(), name='ban-users'),
    path('reports-and-complaints/', views.ReportsAndComplaintsView.as_view(), name='reports-and-complaints'),
    path('emergency-reports-review/', views.EmergencyReportsReviewView.as_view(), name='emergency-reports-review'),
]