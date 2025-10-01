from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomepageView.as_view(), name='homepage'),
    path('privacy-policy/', views.PrivacyPolicyView.as_view(), name='privacy-policy'),
    path('cookie-policy/', views.CookiePolicyView.as_view(), name='cookie-policy'),
    path('terms-of-service/', views.TermsOfServiceView.as_view(), name='terms-of-service'),
    path('tour-page/', views.TourPageView.as_view(), name='tour-page'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('booking-policy/', views.BookingPolicyView.as_view(), name='booking-policy'),
    
    # Authentication URLs
    path('login/', views.login_view, name='login'),
    path('dashboard/login/', views.dashboard_login_redirect, name='dashboard-login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard'),
    
    # Dashboard URLs
    path('dashboard/admin/', views.AdminDashboardView.as_view(), name='admin-dashboard'),
    path('dashboard/guide/', views.GuideDashboardView.as_view(), name='guide-dashboard'),
    path('dashboard/user/', views.UserDashboardView.as_view(), name='user-dashboard'),
    
    # Admin Management URLs
    path('admin/users/', views.AdminUsersView.as_view(), name='admin-users'),
    path('admin/tours/', views.AdminToursView.as_view(), name='admin-tours'),
    path('admin/guides/', views.AdminGuidesView.as_view(), name='admin-guides'),
    path('admin/emergencies/', views.AdminEmergenciesView.as_view(), name='admin-emergencies'),
    path('admin/refunds/', views.AdminRefundsView.as_view(), name='admin-refunds'),
    path('admin/custom-packages/', views.AdminCustomPackagesView.as_view(), name='admin-custom-packages'),
    path('admin/calendar/', views.AdminCalendarView.as_view(), name='admin-calendar'),
    path('admin/settings/', views.AdminSettingsView.as_view(), name='admin-settings'),
    
    # Admin AJAX Actions
    path('admin/ajax/ban-user/', views.ban_user, name='ban-user'),
    path('admin/ajax/assign-guide/', views.assign_guide, name='assign-guide'),
    path('admin/ajax/update-tour-status/', views.update_tour_status, name='update-tour-status'),
    path('admin/ajax/process-refund/', views.process_refund, name='process-refund'),
    path('admin/ajax/process-guide-application/', views.process_guide_application, name='process-guide-application'),
    path('admin/ajax/update-emergency-status/', views.update_emergency_status, name='update-emergency-status'),
    
    # Guide Management URLs
    path('guide/tours/', views.GuideToursView.as_view(), name='guide-tours'),
    path('guide/tour/<int:tour_id>/', views.GuideTourDetailView.as_view(), name='guide-tour-detail'),
    path('guide/messages/', views.GuideMessagesView.as_view(), name='guide-messages'),
    path('guide/emergencies/', views.GuideEmergenciesView.as_view(), name='guide-emergencies'),
    path('guide/calendar/', views.GuideCalendarView.as_view(), name='guide-calendar'),
    
    # Guide AJAX Actions
    path('guide/ajax/update-meal/', views.update_meal_data, name='update-meal-data'),
    path('guide/ajax/update-attendance/', views.update_attendance, name='update-attendance'),
    path('guide/ajax/update-kit/', views.update_kit_distribution, name='update-kit-distribution'),
    path('guide/ajax/update-progress/', views.update_tour_progress, name='update-tour-progress'),
    path('guide/ajax/resolve-support/', views.resolve_support_request, name='resolve-support-request'),
    path('guide/ajax/report-tourist/', views.report_tourist, name='report-tourist'),
    path('guide/ajax/send-message/', views.send_message, name='send-message'),
    
    # Tourist Management URLs
    path('tourist/tours/', views.TouristToursView.as_view(), name='tourist_tours'),
    path('tourist/messages/', views.TouristMessagesView.as_view(), name='tourist-messages'),
    path('tourist/notifications/', views.TouristNotificationsView.as_view(), name='tourist-notifications'),
    path('tourist/calendar/', views.TouristCalendarView.as_view(), name='tourist-calendar'),
    
    # Tourist AJAX Actions
    path('tourist/ajax/emergency-report/', views.submit_emergency_report, name='submit-emergency-report'),
    path('tourist/ajax/weather-check/', views.check_weather, name='check-weather'),
    path('tourist/ajax/join-tour/', views.join_tour, name='join-tour'),
    path('tourist/ajax/send-message/', views.tourist_send_message, name='tourist-send-message'),
]
