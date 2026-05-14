from django.http import HttpResponse
from django.shortcuts import render
from tracker.models import *
# Create your views here.
class DashboardView:
    def dashboard(request):
        return render(request, 'tracker/dashboard.html')


