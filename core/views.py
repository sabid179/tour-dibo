from django.views import View
from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import datetime, timedelta
from .forms import ContactForm
from .models import (Tour, TourBooking, Emergency, UserProfile, GuideApplication, 
                     RefundRequest, CustomPackageRequest, TourPlan, TourExpense, 
                     TourAttendance, Discount, Notification, TourReview, AgencySettings,
                     MealData, KitDistribution, Message, TourProgress, SupportRequest, TouristReport)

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

@method_decorator(login_required, name='dispatch')
class AdminDashboardView(View):
    def get(self, request, *args, **kwargs):
        # Check if user is admin
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Dashboard statistics
        total_tours = Tour.objects.count()
        total_tourists = UserProfile.objects.filter(role='tourist').count()
        total_guides = UserProfile.objects.filter(role='guide').count()
        total_revenue = TourBooking.objects.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
        
        # Tour status counts
        running_tours = Tour.objects.filter(status='running').count()
        pending_tours = Tour.objects.filter(status='pending').count()
        future_tours = Tour.objects.filter(status='pending', start_date__gt=timezone.now()).count()
        completed_tours = Tour.objects.filter(status='completed').count()
        
        # Recent bookings
        recent_bookings = TourBooking.objects.select_related('tourist', 'tour').order_by('-booking_date')[:5]
        
        # Emergency alerts
        open_emergencies = Emergency.objects.filter(status='open').count()
        critical_emergencies = Emergency.objects.filter(status='open', severity='critical').count()
        
        # Popular tours (by clicks and saves)
        popular_tours = Tour.objects.order_by('-clicks', '-saves')[:5]
        
        # Top contributors (guides with most tours)
        top_guides = UserProfile.objects.filter(role='guide').order_by('-total_tours_guided')[:5]
        
        # Pending requests
        pending_guide_applications = GuideApplication.objects.filter(status='pending').count()
        pending_refund_requests = RefundRequest.objects.filter(status='pending').count()
        pending_custom_packages = CustomPackageRequest.objects.filter(status='pending').count()
        
        # Monthly revenue data for chart
        current_month = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        monthly_data = []
        for i in range(6):
            month_start = current_month - timedelta(days=30*i)
            month_end = month_start + timedelta(days=30)
            revenue = TourBooking.objects.filter(
                booking_date__gte=month_start,
                booking_date__lt=month_end
            ).aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
            monthly_data.append({
                'month': month_start.strftime('%b'),
                'revenue': float(revenue)
            })
        
        # Recent activities
        recent_emergencies = Emergency.objects.filter(status='open').order_by('-created_at')[:3]
        recent_applications = GuideApplication.objects.filter(status='pending').order_by('-applied_at')[:3]
        
        context = {
            'total_tours': total_tours,
            'total_tourists': total_tourists,
            'total_guides': total_guides,
            'total_revenue': total_revenue,
            'running_tours': running_tours,
            'pending_tours': pending_tours,
            'future_tours': future_tours,
            'completed_tours': completed_tours,
            'recent_bookings': recent_bookings,
            'open_emergencies': open_emergencies,
            'critical_emergencies': critical_emergencies,
            'popular_tours': popular_tours,
            'top_guides': top_guides,
            'pending_guide_applications': pending_guide_applications,
            'pending_refund_requests': pending_refund_requests,
            'pending_custom_packages': pending_custom_packages,
            'monthly_data': list(reversed(monthly_data)),
            'recent_emergencies': recent_emergencies,
            'recent_applications': recent_applications,
        }
        
        return render(request, "admin/dashboard.html", context)

@method_decorator(login_required, name='dispatch')
class GuideDashboardView(View):
    def get(self, request, *args, **kwargs):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Guide statistics
        my_tours = Tour.objects.filter(guide=request.user)
        total_tours = my_tours.count()
        running_tours = my_tours.filter(status='running').count()
        completed_tours = my_tours.filter(status='completed').count()
        pending_tours = my_tours.filter(status='pending').count()
        
        # Participants served
        total_participants = TourBooking.objects.filter(tour__guide=request.user).count()
        
        # Recent tours
        recent_tours = my_tours.order_by('-start_date')[:5]
        
        # Emergency reports
        my_emergencies = Emergency.objects.filter(tour__guide=request.user, status='open')
        
        # Upcoming tours
        upcoming_tours = my_tours.filter(
            start_date__gte=timezone.now(),
            status__in=['pending', 'running']
        ).order_by('start_date')[:5]
        
        # Support requests
        pending_support = SupportRequest.objects.filter(
            assigned_to=request.user,
            status__in=['open', 'in_progress']
        ).count()
        
        # Messages
        unread_messages = Message.objects.filter(
            recipient=request.user,
            is_read=False
        ).count()
        
        # Today's schedule
        today_tours = my_tours.filter(
            start_date__date=timezone.now().date(),
            status='running'
        )
        
        context = {
            'total_tours': total_tours,
            'running_tours': running_tours,
            'completed_tours': completed_tours,
            'pending_tours': pending_tours,
            'total_participants': total_participants,
            'recent_tours': recent_tours,
            'my_emergencies': my_emergencies,
            'upcoming_tours': upcoming_tours,
            'pending_support': pending_support,
            'unread_messages': unread_messages,
            'today_tours': today_tours,
        }
        
        return render(request, "guide/dashboard.html", context)

@method_decorator(login_required, name='dispatch')
class UserDashboardView(View):
    def get(self, request, *args, **kwargs):
        # Get or create user profile
        profile, created = UserProfile.objects.get_or_create(
            user=request.user,
            defaults={'role': 'tourist'}
        )
        
        # User statistics
        my_bookings = TourBooking.objects.filter(tourist=request.user)
        total_tours = my_bookings.count()
        total_spent = my_bookings.aggregate(Sum('amount_paid'))['amount_paid__sum'] or 0
        
        # Recent bookings
        recent_bookings = my_bookings.select_related('tour').order_by('-booking_date')[:5]
        
        # Upcoming tours
        upcoming_tours = my_bookings.filter(
            tour__start_date__gte=timezone.now()
        ).select_related('tour').order_by('tour__start_date')[:5]
        
        # Saved tours (wishlist) - placeholder for now
        saved_tours = Tour.objects.filter(status='pending').order_by('-created_at')[:5]
        
        context = {
            'profile': profile,
            'total_tours': total_tours,
            'total_spent': total_spent,
            'loyalty_points': profile.loyalty_points,
            'recent_bookings': recent_bookings,
            'upcoming_tours': upcoming_tours,
            'saved_tours': saved_tours,
        }
        
        return render(request, "tourist/dashboard.html", context)

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Handle form (send email / save to DB)
            return HttpResponse("✅ Thank you! Your message has been sent.")
    else:
        form = ContactForm()
    return render(request, "contact.html", {"form": form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            # Redirect based on user role
            try:
                profile = UserProfile.objects.get(user=user)
                if profile.role == 'admin':
                    return redirect('admin-dashboard')
                elif profile.role == 'guide':
                    return redirect('guide-dashboard')
                else:
                    return redirect('user-dashboard')
            except UserProfile.DoesNotExist:
                # Create default profile for user
                UserProfile.objects.create(user=user, role='tourist')
                return redirect('user-dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'dashboard_login.html')

def logout_view(request):
    logout(request)
    return redirect('homepage')

def dashboard_login_redirect(request):
    """Redirect to homepage with login modal trigger"""
    return redirect('/?login=true')

@login_required
def dashboard_redirect(request):
    """Redirect users to appropriate dashboard based on role"""
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role == 'admin':
            return redirect('admin-dashboard')
        elif profile.role == 'guide':
            return redirect('guide-dashboard')
        else:
            return redirect('user-dashboard')
    except UserProfile.DoesNotExist:
        # Create default profile for user
        UserProfile.objects.create(user=request.user, role='tourist')
        return redirect('user-dashboard')

# Admin Management Views
@method_decorator(login_required, name='dispatch')
class AdminUsersView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        users = UserProfile.objects.select_related('user').all()
        context = {'users': users}
        return render(request, 'admin/users.html', context)

@method_decorator(login_required, name='dispatch')
class AdminToursView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        tours = Tour.objects.select_related('guide', 'created_by').all()
        guides = UserProfile.objects.filter(role='guide', status='active')
        context = {'tours': tours, 'guides': guides}
        return render(request, 'admin/tours.html', context)

@method_decorator(login_required, name='dispatch')
class AdminGuidesView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        guides = UserProfile.objects.filter(role='guide').select_related('user')
        applications = GuideApplication.objects.filter(status='pending').select_related('user')
        context = {'guides': guides, 'applications': applications}
        return render(request, 'admin/guides.html', context)

@method_decorator(login_required, name='dispatch')
class AdminEmergenciesView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        emergencies = Emergency.objects.select_related('reporter', 'tour', 'assigned_to').order_by('-created_at')
        context = {'emergencies': emergencies}
        return render(request, 'admin/emergencies.html', context)

@method_decorator(login_required, name='dispatch')
class AdminRefundsView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        refunds = RefundRequest.objects.select_related('booking__tourist', 'booking__tour').order_by('-requested_at')
        context = {'refunds': refunds}
        return render(request, 'admin/refunds.html', context)

@method_decorator(login_required, name='dispatch')
class AdminCustomPackagesView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        packages = CustomPackageRequest.objects.select_related('tourist').order_by('-created_at')
        context = {'packages': packages}
        return render(request, 'admin/custom_packages.html', context)

@method_decorator(login_required, name='dispatch')
class AdminCalendarView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        tours = Tour.objects.select_related('guide').filter(
            start_date__gte=timezone.now()
        ).order_by('start_date')
        context = {'tours': tours}
        return render(request, 'admin/calendar.html', context)

@method_decorator(login_required, name='dispatch')
class AdminSettingsView(View):
    def get(self, request):
        # Check admin permission
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'admin':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        settings, created = AgencySettings.objects.get_or_create(id=1)
        context = {'settings': settings}
        return render(request, 'admin/settings.html', context)

# AJAX Views for Admin Actions
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import json

@login_required
@require_POST
@csrf_exempt
def ban_user(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    user_id = data.get('user_id')
    action = data.get('action')  # 'ban' or 'unban'
    
    try:
        user_profile = UserProfile.objects.get(id=user_id)
        if action == 'ban':
            user_profile.status = 'banned'
            message = f'User {user_profile.user.username} has been banned'
        else:
            user_profile.status = 'active'
            message = f'User {user_profile.user.username} has been unbanned'
        
        user_profile.save()
        return JsonResponse({'success': True, 'message': message})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'User not found'})

@login_required
@require_POST
@csrf_exempt
def assign_guide(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    guide_id = data.get('guide_id')
    
    try:
        tour = Tour.objects.get(id=tour_id)
        guide = User.objects.get(id=guide_id)
        tour.guide = guide
        tour.save()
        
        return JsonResponse({
            'success': True, 
            'message': f'Guide {guide.get_full_name()} assigned to {tour.title}'
        })
    except (Tour.DoesNotExist, User.DoesNotExist):
        return JsonResponse({'success': False, 'message': 'Tour or Guide not found'})

@login_required
@require_POST
@csrf_exempt
def update_tour_status(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    status = data.get('status')
    
    try:
        tour = Tour.objects.get(id=tour_id)
        tour.status = status
        tour.save()
        
        return JsonResponse({
            'success': True, 
            'message': f'Tour status updated to {status}'
        })
    except Tour.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Tour not found'})

@login_required
@require_POST
@csrf_exempt
def process_refund(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    refund_id = data.get('refund_id')
    action = data.get('action')  # 'approve' or 'reject'
    approved_amount = data.get('approved_amount', 0)
    admin_notes = data.get('admin_notes', '')
    
    try:
        refund = RefundRequest.objects.get(id=refund_id)
        
        if action == 'approve':
            refund.status = 'approved'
            refund.approved_amount = approved_amount
            refund.booking.status = 'refunded'
            refund.booking.save()
        else:
            refund.status = 'rejected'
        
        refund.admin_notes = admin_notes
        refund.processed_by = request.user
        refund.processed_at = timezone.now()
        refund.save()
        
        return JsonResponse({
            'success': True, 
            'message': f'Refund request {action}d successfully'
        })
    except RefundRequest.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Refund request not found'})

@login_required
@require_POST
@csrf_exempt
def process_guide_application(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    application_id = data.get('application_id')
    action = data.get('action')  # 'approve', 'reject', 'shortlist'
    admin_notes = data.get('admin_notes', '')
    
    try:
        application = GuideApplication.objects.get(id=application_id)
        
        if action == 'approve':
            application.status = 'approved'
            # Update user profile to guide
            user_profile, created = UserProfile.objects.get_or_create(user=application.user)
            user_profile.role = 'guide'
            user_profile.status = 'active'
            user_profile.save()
        elif action == 'shortlist':
            application.status = 'shortlisted'
        else:
            application.status = 'rejected'
        
        application.admin_notes = admin_notes
        application.reviewed_by = request.user
        application.reviewed_at = timezone.now()
        application.save()
        
        return JsonResponse({
            'success': True, 
            'message': f'Application {action}d successfully'
        })
    except GuideApplication.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Application not found'})

@login_required
@require_POST
@csrf_exempt
def update_emergency_status(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'admin':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    emergency_id = data.get('emergency_id')
    status = data.get('status')
    admin_notes = data.get('admin_notes', '')
    
    try:
        emergency = Emergency.objects.get(id=emergency_id)
        emergency.status = status
        emergency.admin_notes = admin_notes
        emergency.assigned_to = request.user
        
        if status == 'resolved':
            emergency.resolved_at = timezone.now()
        elif status == 'acknowledged':
            emergency.acknowledged_at = timezone.now()
        
        emergency.save()
        
        return JsonResponse({
            'success': True, 
            'message': f'Emergency status updated to {status}'
        })
    except Emergency.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Emergency not found'})

# Guide Management Views
@method_decorator(login_required, name='dispatch')
class GuideToursView(View):
    def get(self, request):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Get guide's tours with different filters
        status_filter = request.GET.get('status', 'all')
        if status_filter == 'all':
            my_tours = Tour.objects.filter(guide=request.user)
        else:
            my_tours = Tour.objects.filter(guide=request.user, status=status_filter)
        
        # Get other tours for exploration
        other_tours = Tour.objects.exclude(guide=request.user).filter(status='pending')[:10]
        
        context = {
            'my_tours': my_tours.order_by('-start_date'),
            'other_tours': other_tours,
            'status_filter': status_filter
        }
        return render(request, 'guide/tours.html', context)

@method_decorator(login_required, name='dispatch')
class GuideTourDetailView(View):
    def get(self, request, tour_id):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        try:
            tour = Tour.objects.get(id=tour_id, guide=request.user)
        except Tour.DoesNotExist:
            return redirect('guide-tours')
        
        # Get tour participants
        participants = TourBooking.objects.filter(tour=tour).select_related('tourist')
        
        # Get tour plans
        plans = TourPlan.objects.filter(tour=tour).order_by('day_number')
        
        # Get expenses
        expenses = TourExpense.objects.filter(tour=tour).order_by('-date')
        
        # Get attendance records
        attendance = TourAttendance.objects.filter(tour=tour).order_by('-date')
        
        # Get meal data
        meals = MealData.objects.filter(tour=tour).order_by('-date')
        
        # Get kit distributions
        kits = KitDistribution.objects.filter(tour=tour).select_related('participant')
        
        # Get progress updates
        progress = TourProgress.objects.filter(tour=tour).order_by('day_number')
        
        # Get emergencies
        emergencies = Emergency.objects.filter(tour=tour).order_by('-created_at')
        
        context = {
            'tour': tour,
            'participants': participants,
            'plans': plans,
            'expenses': expenses,
            'attendance': attendance,
            'meals': meals,
            'kits': kits,
            'progress': progress,
            'emergencies': emergencies,
        }
        return render(request, 'guide/tour_detail.html', context)

@method_decorator(login_required, name='dispatch')
class GuideMessagesView(View):
    def get(self, request):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Get direct messages
        direct_messages = Message.objects.filter(
            Q(sender=request.user) | Q(recipient=request.user),
            message_type='direct'
        ).order_by('-created_at')
        
        # Get group messages for guide's tours
        my_tours = Tour.objects.filter(guide=request.user)
        group_messages = Message.objects.filter(
            tour__in=my_tours,
            message_type='group'
        ).order_by('-created_at')
        
        # Get support requests
        support_requests = SupportRequest.objects.filter(
            assigned_to=request.user
        ).order_by('-created_at')
        
        context = {
            'direct_messages': direct_messages,
            'group_messages': group_messages,
            'support_requests': support_requests,
        }
        return render(request, 'guide/messages.html', context)

@method_decorator(login_required, name='dispatch')
class GuideEmergenciesView(View):
    def get(self, request):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Get emergencies for guide's tours
        emergencies = Emergency.objects.filter(
            tour__guide=request.user
        ).order_by('-created_at')
        
        context = {'emergencies': emergencies}
        return render(request, 'guide/emergencies.html', context)

@method_decorator(login_required, name='dispatch')
class GuideCalendarView(View):
    def get(self, request):
        # Check if user is guide
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'guide':
                return redirect('homepage')
        except UserProfile.DoesNotExist:
            return redirect('homepage')
        
        # Get guide's scheduled tours
        tours = Tour.objects.filter(
            guide=request.user,
            start_date__gte=timezone.now() - timedelta(days=30)
        ).order_by('start_date')
        
        context = {'tours': tours}
        return render(request, 'guide/calendar.html', context)

# Guide AJAX Actions
@login_required
@require_POST
@csrf_exempt
def update_meal_data(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    meal_data = data.get('meal_data')
    
    try:
        tour = Tour.objects.get(id=tour_id, guide=request.user)
        
        meal = MealData.objects.create(
            tour=tour,
            meal_type=meal_data['type'],
            date=meal_data['date'],
            location=meal_data['location'],
            menu_items=meal_data['menu'],
            cost_per_person=meal_data['cost'],
            participants_count=meal_data['participants'],
            notes=meal_data.get('notes', ''),
            updated_by=request.user
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Meal data updated successfully'
        })
    except Tour.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Tour not found'})

@login_required
@require_POST
@csrf_exempt
def update_attendance(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    attendance_data = data.get('attendance')
    
    try:
        tour = Tour.objects.get(id=tour_id, guide=request.user)
        
        for record in attendance_data:
            participant = User.objects.get(id=record['participant_id'])
            TourAttendance.objects.update_or_create(
                tour=tour,
                participant=participant,
                date=record['date'],
                defaults={
                    'is_present': record['present'],
                    'notes': record.get('notes', ''),
                    'marked_by': request.user
                }
            )
        
        return JsonResponse({
            'success': True,
            'message': 'Attendance updated successfully'
        })
    except (Tour.DoesNotExist, User.DoesNotExist):
        return JsonResponse({'success': False, 'message': 'Tour or participant not found'})

@login_required
@require_POST
@csrf_exempt
def update_kit_distribution(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    distribution_id = data.get('distribution_id')
    status = data.get('status')
    notes = data.get('notes', '')
    
    try:
        distribution = KitDistribution.objects.get(
            id=distribution_id,
            tour__guide=request.user
        )
        distribution.status = status
        distribution.notes = notes
        distribution.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Kit distribution updated successfully'
        })
    except KitDistribution.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Distribution record not found'})

@login_required
@require_POST
@csrf_exempt
def update_tour_progress(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    progress_data = data.get('progress')
    
    try:
        tour = Tour.objects.get(id=tour_id, guide=request.user)
        
        progress, created = TourProgress.objects.update_or_create(
            tour=tour,
            day_number=progress_data['day_number'],
            defaults={
                'activities_completed': progress_data['completed'],
                'next_activities': progress_data['next'],
                'participants_present': progress_data['participants'],
                'weather_conditions': progress_data.get('weather', ''),
                'challenges_faced': progress_data.get('challenges', ''),
                'photos': progress_data.get('photos', ''),
                'guide_notes': progress_data.get('notes', ''),
                'updated_by': request.user
            }
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Tour progress updated successfully'
        })
    except Tour.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Tour not found'})

@login_required
@require_POST
@csrf_exempt
def resolve_support_request(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    request_id = data.get('request_id')
    response = data.get('response')
    
    try:
        support_request = SupportRequest.objects.get(
            id=request_id,
            assigned_to=request.user
        )
        support_request.response = response
        support_request.status = 'resolved'
        support_request.resolved_at = timezone.now()
        support_request.save()
        
        return JsonResponse({
            'success': True,
            'message': 'Support request resolved successfully'
        })
    except SupportRequest.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Support request not found'})

@login_required
@require_POST
@csrf_exempt
def report_tourist(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tourist_id = data.get('tourist_id')
    tour_id = data.get('tour_id')
    report_data = data.get('report')
    
    try:
        tourist = User.objects.get(id=tourist_id)
        tour = Tour.objects.get(id=tour_id, guide=request.user)
        
        report = TouristReport.objects.create(
            reporter=request.user,
            reported_tourist=tourist,
            tour=tour,
            report_type=report_data['type'],
            description=report_data['description'],
            evidence=report_data.get('evidence', ''),
            action_taken=report_data.get('action', '')
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Tourist report submitted successfully'
        })
    except (User.DoesNotExist, Tour.DoesNotExist):
        return JsonResponse({'success': False, 'message': 'Tourist or tour not found'})

@login_required
@require_POST  
@csrf_exempt
def send_message(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'guide':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    message_data = data.get('message')
    
    try:
        recipient = None
        tour = None
        
        if message_data['type'] == 'direct':
            recipient = User.objects.get(id=message_data['recipient_id'])
        elif message_data['type'] == 'group':
            tour = Tour.objects.get(id=message_data['tour_id'], guide=request.user)
        
        message = Message.objects.create(
            sender=request.user,
            recipient=recipient,
            tour=tour,
            message_type=message_data['type'],
            subject=message_data.get('subject', ''),
            content=message_data['content']
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Message sent successfully'
        })
    except (User.DoesNotExist, Tour.DoesNotExist):
        return JsonResponse({'success': False, 'message': 'Recipient or tour not found'})

# Tourist Management Views
class TouristToursView(View):
    def get(self, request):
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'tourist':
                return redirect('dashboard')
        except UserProfile.DoesNotExist:
            return redirect('login')
        
        context = {
            'user': request.user,
            'profile': profile,
        }
        return render(request, "tourist/tours.html", context)

class TouristMessagesView(View):
    def get(self, request):
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'tourist':
                return redirect('dashboard')
        except UserProfile.DoesNotExist:
            return redirect('login')
        
        context = {
            'user': request.user,
            'profile': profile,
        }
        return render(request, "tourist/messages.html", context)

class TouristNotificationsView(View):
    def get(self, request):
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'tourist':
                return redirect('dashboard')
        except UserProfile.DoesNotExist:
            return redirect('login')
        
        context = {
            'user': request.user,
            'profile': profile,
        }
        return render(request, "tourist/notifications.html", context)

class TouristCalendarView(View):
    def get(self, request):
        try:
            profile = UserProfile.objects.get(user=request.user)
            if profile.role != 'tourist':
                return redirect('dashboard')
        except UserProfile.DoesNotExist:
            return redirect('login')
        
        context = {
            'user': request.user,
            'profile': profile,
        }
        return render(request, "tourist/calendar.html", context)

# Tourist AJAX Actions
@login_required
@require_POST
@csrf_exempt
def submit_emergency_report(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'tourist':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    emergency_data = data.get('emergency')
    
    try:
        tour = None
        if emergency_data.get('tour_id'):
            tour = Tour.objects.get(id=emergency_data.get('tour_id'))
        
        emergency = Emergency.objects.create(
            reporter=request.user,
            tour=tour,
            emergency_type=emergency_data['type'],
            description=emergency_data['description'],
            location=emergency_data.get('location', ''),
            severity=emergency_data.get('severity', 'medium'),
            contact_number=emergency_data.get('contact', '')
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Emergency report submitted successfully',
            'report_id': emergency.id
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})

@login_required
@require_POST
@csrf_exempt
def check_weather(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'tourist':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    location = data.get('location')
    
    # Mock weather data - in real implementation, you would call a weather API
    weather_data = {
        'location': location,
        'temperature': '22°C',
        'condition': 'Partly Cloudy',
        'humidity': '65%',
        'wind': '12 km/h',
        'forecast': [
            {'day': 'Today', 'high': '24°C', 'low': '18°C', 'condition': 'Partly Cloudy'},
            {'day': 'Tomorrow', 'high': '26°C', 'low': '20°C', 'condition': 'Sunny'},
            {'day': 'Day 3', 'high': '23°C', 'low': '17°C', 'condition': 'Light Rain'},
        ]
    }
    
    return JsonResponse({
        'success': True,
        'weather': weather_data
    })

@login_required
@require_POST
@csrf_exempt
def join_tour(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'tourist':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    tour_id = data.get('tour_id')
    
    try:
        tour = Tour.objects.get(id=tour_id)
        
        # Check if already registered
        if TourBooking.objects.filter(tourist=request.user, tour=tour).exists():
            return JsonResponse({'success': False, 'message': 'Already registered for this tour'})
        
        # Check capacity
        current_registrations = TourBooking.objects.filter(tour=tour).count()
        if current_registrations >= tour.max_participants:
            return JsonResponse({'success': False, 'message': 'Tour is full'})
        
        booking = TourBooking.objects.create(
            tourist=request.user,
            tour=tour,
            amount_paid=tour.price,
            status='confirmed'
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Successfully joined the tour!',
            'booking_id': booking.id
        })
    except Tour.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Tour not found'})

@login_required
@require_POST
@csrf_exempt
def tourist_send_message(request):
    try:
        profile = UserProfile.objects.get(user=request.user)
        if profile.role != 'tourist':
            return JsonResponse({'success': False, 'message': 'Unauthorized'})
    except UserProfile.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Unauthorized'})
    
    data = json.loads(request.body)
    message_data = data.get('message')
    
    try:
        recipient = None
        tour = None
        
        if message_data['type'] == 'guide':
            recipient = User.objects.get(id=message_data['recipient_id'])
        elif message_data['type'] == 'support':
            # Create support ticket
            support_request = SupportRequest.objects.create(
                requester=request.user,
                subject=message_data.get('subject', 'Support Request'),
                description=message_data['content'],
                priority=message_data.get('priority', 'medium'),
                category=message_data.get('category', 'general')
            )
            return JsonResponse({
                'success': True,
                'message': 'Support request submitted successfully'
            })
        
        message = Message.objects.create(
            sender=request.user,
            recipient=recipient,
            tour=tour,
            message_type='direct',
            subject=message_data.get('subject', ''),
            content=message_data['content']
        )
        
        return JsonResponse({
            'success': True,
            'message': 'Message sent successfully'
        })
    except User.DoesNotExist:
        return JsonResponse({'success': False, 'message': 'Recipient not found'})