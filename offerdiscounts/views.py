from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class CreateOfferDiscountView(TemplateView):
    template_name = 'offerdiscounts/create-offer-discounts.html'

class OfferListView(TemplateView):
    template_name = 'offerdiscounts/offers.html'

class LoyaltyPointsView(TemplateView):
    template_name = 'offerdiscounts/loyalty-points.html'
