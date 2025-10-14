from django.urls import path
from . import views

app_name = 'tours'

urlpatterns = [
    path('tour-page/', views.TourPageView.as_view(), name='tour-page'),
]
