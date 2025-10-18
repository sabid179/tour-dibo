from django.shortcuts import render
from django.http import HttpResponse
from django.views.generic import TemplateView

# Create your views here.
class RefundRequestReviewView(TemplateView):
    template_name = "payments/refund-request-review.html"

class ExpenseTrackerView(TemplateView):
    template_name = "payments/expense-tracker.html"
    
class RequestMoneyView(TemplateView):
    template_name = "payments/request-money.html"

class RefundsView(TemplateView):
    template_name = 'refunds.html'