from django.shortcuts import render
from django.views.generic import TemplateView

class TouristDashboardView(TemplateView):
    template_name = 'tourist/dashboard.html'


class TopContributorsView(TemplateView):
    template_name = 'tourist/top-contributors.html'


class RequestForSupportView(TemplateView):
    template_name = 'tourist/request-for-support.html'


class TouristMyToursView(TemplateView):
    template_name = 'tourist/my-tours.html'


class TouristWishlistView(TemplateView):
    template_name = 'tourist/wishlist.html'
