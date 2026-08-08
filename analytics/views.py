from django.shortcuts import render

def analytics_home(request):
    return render(request, 'analytics/dashboard.html')
