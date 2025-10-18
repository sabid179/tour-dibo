from django.urls import path
from . import views

urlpatterns = [
    path("create-offer-discounts/", views.CreateOfferDiscountView.as_view(), name="create-offer-discounts"),
    path("offers/", views.OfferListView.as_view(), name="offers"),
    path("loyalty-points/", views.LoyaltyPointsView.as_view(), name="loyalty-points"),
]