from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path('admin/', admin.site.urls),  # Django's built-in admin
    path('admin/', include('admin.urls')),  # Your custom admin
    path('authentication/', include('authentication.urls')),
    path('guide/', include('guide.urls')),
    path('tourist/', include('tourist.urls')),
    path('tours/', include('tours.urls')),
    path('offerdiscounts/', include('offerdiscounts.urls')),
    path('payments/', include('payments.urls')),
    path('', include('core.urls')),
]
