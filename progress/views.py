from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def analytics(request):
    return render(request, 'dashboard/analytics/dashboard.html')