from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import (UserProfile, Tour, TourBooking, Emergency, GuideApplication,
                         RefundRequest, CustomPackageRequest, Discount, Notification, TourReview)
from django.utils import timezone
from datetime import timedelta
import random

class Command(BaseCommand):
    help = 'Create sample data for testing dashboards'

    def handle(self, *args, **options):
        # Create sample users
        users_data = [
            {'username': 'admin', 'password': 'admin123', 'first_name': 'Admin', 'last_name': 'User', 'email': 'admin@tourdibo.com', 'role': 'admin'},
            {'username': 'guide', 'password': 'guide123', 'first_name': 'John', 'last_name': 'Guide', 'email': 'guide@tourdibo.com', 'role': 'guide'},
            {'username': 'user', 'password': 'user123', 'first_name': 'Jane', 'last_name': 'Tourist', 'email': 'user@tourdibo.com', 'role': 'tourist'},
        ]

        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'first_name': user_data['first_name'],
                    'last_name': user_data['last_name'],
                    'email': user_data['email'],
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                
            profile, created = UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'role': user_data['role'],
                    'loyalty_points': random.randint(100, 1000)
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created user: {user.username} ({profile.role})'))

        # Create sample tours
        guide_user = User.objects.get(username='guide')
        admin_user = User.objects.get(username='admin')
        
        tours_data = [
            {
                'title': 'Amazing Dhaka City Tour',
                'description': 'Explore the vibrant capital city of Bangladesh',
                'location': 'Dhaka',
                'price': 50.00,
                'max_participants': 20,
                'current_participants': 15,
                'status': 'running'
            },
            {
                'title': 'Beautiful Cox\'s Bazar Beach',
                'description': 'Visit the longest natural sea beach in the world',
                'location': 'Cox\'s Bazar',
                'price': 150.00,
                'max_participants': 25,
                'current_participants': 20,
                'status': 'pending'
            },
            {
                'title': 'Sylhet Tea Garden Adventure',
                'description': 'Experience the lush tea gardens of Sylhet',
                'location': 'Sylhet',
                'price': 80.00,
                'max_participants': 15,
                'current_participants': 12,
                'status': 'completed'
            }
        ]

        for tour_data in tours_data:
            tour, created = Tour.objects.get_or_create(
                title=tour_data['title'],
                defaults={
                    **tour_data,
                    'guide': guide_user,
                    'created_by': admin_user,
                    'start_date': timezone.now() + timedelta(days=random.randint(1, 30)),
                    'end_date': timezone.now() + timedelta(days=random.randint(31, 60)),
                    'clicks': random.randint(50, 500),
                    'saves': random.randint(10, 100)
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created tour: {tour.title}'))

        # Create sample bookings
        tourist_user = User.objects.get(username='user')
        tours = Tour.objects.all()
        
        for tour in tours[:2]:  # Create bookings for first 2 tours
            booking, created = TourBooking.objects.get_or_create(
                tourist=tourist_user,
                tour=tour,
                defaults={
                    'amount_paid': tour.price,
                    'status': 'confirmed'
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created booking: {tourist_user.username} -> {tour.title}'))

        # Create sample guide applications
        for i in range(3):
            user = User.objects.create_user(
                username=f'applicant{i+1}',
                password='password',
                first_name=f'Applicant{i+1}',
                last_name='User',
                email=f'applicant{i+1}@example.com'
            )
            
            application, created = GuideApplication.objects.get_or_create(
                user=user,
                defaults={
                    'experience_description': f'I have {i+2} years of tourism experience',
                    'languages': 'English, Bengali',
                    'expected_salary': 500 + (i * 100),
                    'availability': 'Weekends and holidays',
                    'motivation': 'Passionate about showing people the beauty of Bangladesh',
                    'status': 'pending' if i < 2 else 'shortlisted'
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created guide application: {user.username}'))

        # Create sample emergencies
        emergency_data = [
            {
                'emergency_type': 'medical',
                'severity': 'high',
                'description': 'Tourist injured during hiking',
                'location': 'Bandarban Hills',
                'contact_number': '+8801234567890',
                'status': 'open'
            },
            {
                'emergency_type': 'weather',
                'severity': 'medium',
                'description': 'Heavy rain affecting tour schedule',
                'location': 'Cox\'s Bazar',
                'contact_number': '+8801234567891',
                'status': 'in_progress'
            }
        ]
        
        for data in emergency_data:
            emergency, created = Emergency.objects.get_or_create(
                reporter=tourist_user,
                tour=tours[0],
                emergency_type=data['emergency_type'],
                defaults=data
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created emergency: {data["emergency_type"]}'))

        # Create sample refund requests
        refund, created = RefundRequest.objects.get_or_create(
            booking=TourBooking.objects.first(),
            defaults={
                'reason': 'Family emergency, cannot attend the tour',
                'requested_amount': 100.00,
                'status': 'pending'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created refund request'))

        # Create sample custom package requests
        package, created = CustomPackageRequest.objects.get_or_create(
            tourist=tourist_user,
            title='Custom Sylhet Tea Garden Tour',
            defaults={
                'description': 'Want a private tour of Sylhet tea gardens with photography focus',
                'preferred_location': 'Sylhet',
                'preferred_dates': 'December 2025',
                'group_size': 4,
                'budget_range': '$300-400',
                'special_requirements': 'Professional photographer guide needed',
                'status': 'pending'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created custom package request'))

        # Create sample discounts
        discount, created = Discount.objects.get_or_create(
            code='WINTER2025',
            defaults={
                'description': 'Winter season discount',
                'discount_type': 'percentage',
                'discount_value': 20,
                'min_amount': 50,
                'max_uses': 100,
                'valid_from': timezone.now(),
                'valid_until': timezone.now() + timedelta(days=60),
                'created_by': admin_user
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created discount offer'))

        # Create sample notifications
        notification, created = Notification.objects.get_or_create(
            recipient=tourist_user,
            sender=admin_user,
            title='Welcome to TourDibo!',
            defaults={
                'message': 'Thank you for joining TourDibo. Explore amazing tours and create memories!',
                'notification_type': 'info'
            }
        )
        
        if created:
            self.stdout.write(self.style.SUCCESS('Created notification'))

        # Create sample tour reviews
        for tour in tours:
            review, created = TourReview.objects.get_or_create(
                tour=tour,
                reviewer=tourist_user,
                defaults={
                    'guide_rating': random.randint(4, 5),
                    'tour_rating': random.randint(4, 5),
                    'review_text': 'Amazing experience! The guide was knowledgeable and the locations were breathtaking.',
                    'is_verified': True
                }
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created review for: {tour.title}'))

        # Update user profiles with additional data
        guide_profile = UserProfile.objects.get(user__username='guide')
        guide_profile.experience_years = 5
        guide_profile.languages = 'English, Bengali, Hindi'
        guide_profile.bio = 'Experienced tour guide with passion for Bangladesh tourism'
        guide_profile.rating = 4.8
        guide_profile.total_tours_guided = 25
        guide_profile.is_available = True
        guide_profile.save()

        tourist_profile = UserProfile.objects.get(user__username='user')
        tourist_profile.loyalty_points = 250
        tourist_profile.save()

        self.stdout.write(self.style.SUCCESS('Sample data created successfully!'))