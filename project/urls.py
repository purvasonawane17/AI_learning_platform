from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('analytics/', include('analytics.urls')),
    path('certificate/', include('certificate.urls')),
    path('planner/', include('planner.urls')),
]
