from django.urls import path
from . import views

urlpatterns = [
    path("create-offer-discounts/", views.CreateOfferDiscountView.as_view(), name="create-offer-discounts"),
]