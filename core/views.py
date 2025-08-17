from django.views import View
from django.shortcuts import render

class HomepageView(View):
    def get(self, request, *args, **kwargs):
        return render(request, "index.html")