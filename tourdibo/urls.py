# from django.contrib import admin

from django.urls import path, include
from django.conf.urls import handler404
from django.shortcuts import render

def custom_404(request, exception=None):
    return render(request, '404.html', status=404)

handler404 = 'tourdibo.urls.custom_404'

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('tours/', include('tours.urls')),
]
