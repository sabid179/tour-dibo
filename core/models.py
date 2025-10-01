from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('guide', 'Guide'),
        ('tourist', 'Tourist'),
    ]
    
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('banned', 'Banned'),
        ('pending', 'Pending'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='tourist')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='active')
    phone = models.CharField(max_length=15, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    loyalty_points = models.IntegerField(default=0)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    experience_years = models.IntegerField(default=0, help_text="For guides only")
    languages = models.CharField(max_length=200, blank=True, help_text="Comma-separated languages")
    bio = models.TextField(blank=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    total_tours_guided = models.IntegerField(default=0)
    is_available = models.BooleanField(default=True)
    last_location_lat = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True)
    last_location_lng = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True)
    last_location_update = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.role}"

class GuideApplication(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('shortlisted', 'Shortlisted'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    experience_description = models.TextField()
    certifications = models.TextField(blank=True)
    languages = models.CharField(max_length=200)
    expected_salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    availability = models.TextField()
    motivation = models.TextField()
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    applied_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_applications')
    admin_notes = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.status}"

class Tour(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('pending', 'Pending'),  
        ('running', 'Running'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    
    DIFFICULTY_CHOICES = [
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('hard', 'Hard'),
        ('extreme', 'Extreme'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    discounted_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    max_participants = models.IntegerField()
    current_participants = models.IntegerField(default=0)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='moderate')
    guide = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='guided_tours')
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tours')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    clicks = models.IntegerField(default=0)
    saves = models.IntegerField(default=0)
    featured_image = models.ImageField(upload_to='tours/', blank=True, null=True)
    gallery_images = models.TextField(blank=True, help_text="Comma-separated image URLs")
    includes = models.TextField(blank=True, help_text="What's included in the tour")
    excludes = models.TextField(blank=True, help_text="What's not included")
    requirements = models.TextField(blank=True, help_text="Requirements for participants")
    itinerary = models.TextField(blank=True, help_text="Day-by-day itinerary")
    is_featured = models.BooleanField(default=False)
    is_trending = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    total_reviews = models.IntegerField(default=0)
    
    def __str__(self):
        return self.title

class TourPlan(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='plans')
    day_number = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    activities = models.TextField()
    meals = models.CharField(max_length=100, blank=True)
    accommodation = models.CharField(max_length=200, blank=True)
    estimated_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['day_number']
    
    def __str__(self):
        return f"{self.tour.title} - Day {self.day_number}"

class TourExpense(models.Model):
    CATEGORY_CHOICES = [
        ('transport', 'Transportation'),
        ('accommodation', 'Accommodation'),
        ('food', 'Food & Beverage'),
        ('activity', 'Activities'),
        ('guide', 'Guide Fee'),
        ('equipment', 'Equipment'),
        ('emergency', 'Emergency'),
        ('other', 'Other'),
    ]
    
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='expenses')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateTimeField()
    receipt = models.ImageField(upload_to='receipts/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.tour.title} - {self.category} - ${self.amount}"

class TourAttendance(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='attendance_records')
    participant = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField()
    is_present = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    marked_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='marked_attendance')
    marked_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['tour', 'participant', 'date']
    
    def __str__(self):
        return f"{self.tour.title} - {self.participant.username} - {self.date}"

class Discount(models.Model):
    code = models.CharField(max_length=50, unique=True)
    description = models.CharField(max_length=200)
    discount_type = models.CharField(max_length=10, choices=[('percentage', 'Percentage'), ('fixed', 'Fixed Amount')])
    discount_value = models.DecimalField(max_digits=10, decimal_places=2)
    min_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    max_uses = models.IntegerField(null=True, blank=True)
    current_uses = models.IntegerField(default=0)
    valid_from = models.DateTimeField()
    valid_until = models.DateTimeField()
    is_active = models.BooleanField(default=True)
    applicable_tours = models.ManyToManyField(Tour, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.code} - {self.discount_value}{'%' if self.discount_type == 'percentage' else '$'}"

class TourBooking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('refunded', 'Refunded'),
        ('completed', 'Completed'),
    ]
    
    tourist = models.ForeignKey(User, on_delete=models.CASCADE)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    booking_date = models.DateTimeField(auto_now_add=True)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    discount_applied = models.ForeignKey(Discount, on_delete=models.SET_NULL, null=True, blank=True)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    special_requests = models.TextField(blank=True)
    emergency_contact = models.CharField(max_length=100, blank=True)
    dietary_requirements = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.tourist.username} - {self.tour.title}"

class CustomPackageRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('converted', 'Converted to Tour'),
    ]
    
    tourist = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    preferred_location = models.CharField(max_length=100)
    preferred_dates = models.TextField()
    group_size = models.IntegerField()
    budget_range = models.CharField(max_length=100)
    special_requirements = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    admin_response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reviewed_packages')
    
    def __str__(self):
        return f"{self.tourist.username} - {self.title}"

class RefundRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('processed', 'Processed'),
    ]
    
    booking = models.OneToOneField(TourBooking, on_delete=models.CASCADE)
    reason = models.TextField()
    requested_amount = models.DecimalField(max_digits=10, decimal_places=2)
    approved_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    admin_notes = models.TextField(blank=True)
    requested_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='processed_refunds')
    
    def __str__(self):
        return f"Refund: {self.booking.tourist.username} - {self.booking.tour.title}"

class Emergency(models.Model):
    EMERGENCY_TYPES = [
        ('medical', 'Medical'),
        ('safety', 'Safety'),
        ('lost', 'Lost/Missing'),
        ('weather', 'Weather'),
        ('equipment', 'Equipment Failure'),
        ('transport', 'Transportation'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('acknowledged', 'Acknowledged'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('false_alarm', 'False Alarm'),
    ]
    
    SEVERITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reported_emergencies')
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    emergency_type = models.CharField(max_length=20, choices=EMERGENCY_TYPES)
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='medium')
    description = models.TextField()
    location = models.CharField(max_length=200, blank=True)
    contact_number = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_emergencies')
    admin_notes = models.TextField(blank=True)
    resolution_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    acknowledged_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.emergency_type} - {self.tour.title} - {self.severity}"

class Notification(models.Model):
    TYPE_CHOICES = [
        ('info', 'Information'),
        ('warning', 'Warning'),
        ('success', 'Success'),
        ('emergency', 'Emergency'),
        ('booking', 'Booking'),
        ('tour', 'Tour Update'),
        ('system', 'System'),
    ]
    
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_notifications', null=True, blank=True)
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=15, choices=TYPE_CHOICES, default='info')
    is_read = models.BooleanField(default=False)
    is_email_sent = models.BooleanField(default=False)
    related_tour = models.ForeignKey(Tour, on_delete=models.CASCADE, null=True, blank=True)
    related_booking = models.ForeignKey(TourBooking, on_delete=models.CASCADE, null=True, blank=True)
    related_emergency = models.ForeignKey(Emergency, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.recipient.username} - {self.title}"

class TourReview(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE)
    guide_rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    tour_rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    review_text = models.TextField()
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['tour', 'reviewer']
    
    def __str__(self):
        return f"{self.tour.title} - {self.reviewer.username} - {self.tour_rating}/5"

class MealData(models.Model):
    MEAL_TYPES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    ]
    
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='meals')
    meal_type = models.CharField(max_length=15, choices=MEAL_TYPES)
    date = models.DateField()
    location = models.CharField(max_length=200)
    menu_items = models.TextField()
    cost_per_person = models.DecimalField(max_digits=8, decimal_places=2)
    participants_count = models.IntegerField(default=0)
    total_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        self.total_cost = self.cost_per_person * self.participants_count
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.tour.title} - {self.meal_type} - {self.date}"

class KitDistribution(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('distributed', 'Distributed'),
        ('partial', 'Partially Distributed'),
        ('completed', 'Completed'),
    ]
    
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='kit_distributions')
    participant = models.ForeignKey(User, on_delete=models.CASCADE)
    items = models.TextField(help_text="JSON list of kit items")
    distribution_date = models.DateTimeField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='pending')
    notes = models.TextField(blank=True)
    distributed_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='distributed_kits')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.tour.title} - {self.participant.username} - {self.status}"

class Message(models.Model):
    MESSAGE_TYPES = [
        ('direct', 'Direct Message'),
        ('group', 'Group Message'),
        ('support', 'Support Request'),
        ('report', 'Report'),
        ('emergency', 'Emergency'),
    ]
    
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_messages')
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages', null=True, blank=True)
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, null=True, blank=True)
    message_type = models.CharField(max_length=15, choices=MESSAGE_TYPES, default='direct')
    subject = models.CharField(max_length=200, blank=True)
    content = models.TextField()
    is_read = models.BooleanField(default=False)
    is_resolved = models.BooleanField(default=False)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    attachments = models.TextField(blank=True, help_text="JSON list of attachment URLs")
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.sender.username} -> {self.recipient.username if self.recipient else 'Group'}: {self.subject}"

class TourProgress(models.Model):
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, related_name='progress_updates')
    day_number = models.IntegerField()
    activities_completed = models.TextField()
    next_activities = models.TextField()
    participants_present = models.IntegerField()
    weather_conditions = models.CharField(max_length=100, blank=True)
    challenges_faced = models.TextField(blank=True)
    photos = models.TextField(blank=True, help_text="JSON list of photo URLs")
    guide_notes = models.TextField(blank=True)
    updated_by = models.ForeignKey(User, on_delete=models.CASCADE)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['tour', 'day_number']
        ordering = ['day_number']
    
    def __str__(self):
        return f"{self.tour.title} - Day {self.day_number}"

class SupportRequest(models.Model):
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]
    
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='support_requests')
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_support')
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='open')
    response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    resolved_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.title} - {self.requester.username}"

class TouristReport(models.Model):
    REPORT_TYPES = [
        ('behavior', 'Inappropriate Behavior'),
        ('safety', 'Safety Violation'),
        ('non_compliance', 'Non-compliance'),
        ('damage', 'Property Damage'),
        ('other', 'Other'),
    ]
    
    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='filed_reports')
    reported_tourist = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_reports')
    tour = models.ForeignKey(Tour, on_delete=models.CASCADE)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    description = models.TextField()
    evidence = models.TextField(blank=True, help_text="Photos, videos, witness statements")
    action_taken = models.TextField(blank=True)
    admin_notes = models.TextField(blank=True)
    status = models.CharField(max_length=15, choices=[('pending', 'Pending'), ('reviewed', 'Reviewed'), ('resolved', 'Resolved')], default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    
    def __str__(self):
        return f"Report: {self.reported_tourist.username} by {self.reporter.username}"

class AgencySettings(models.Model):
    name = models.CharField(max_length=200, default="TourDibo")
    description = models.TextField(blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    website = models.URLField(blank=True)
    logo = models.ImageField(upload_to='agency/', blank=True, null=True)
    emergency_contact = models.CharField(max_length=20)
    business_hours = models.CharField(max_length=100, blank=True)
    social_media = models.JSONField(default=dict, blank=True)
    terms_of_service = models.TextField(blank=True)
    privacy_policy = models.TextField(blank=True)
    refund_policy = models.TextField(blank=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Agency Settings"
        verbose_name_plural = "Agency Settings"
    
    def __str__(self):
        return self.name
