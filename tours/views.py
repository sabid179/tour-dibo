from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class TourPageView(TemplateView):
    template_name = 'tours/tour-page.html'