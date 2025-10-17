from django.urls import path
from . import views

urlpatterns = [
    path('refund-request-review/', views.RefundRequestReviewView.as_view(), name='refund-request-review'),
    path('expense-tracker/', views.ExpenseTrackerView.as_view(), name='expense-tracker'),
]