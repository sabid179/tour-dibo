# from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('categories/', include('tours.categories_urls')),
    path('packages/', include('tours.packages_urls')),
]
