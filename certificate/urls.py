from django.urls import path
from . import views

urlpatterns = [
    path('', views.certificate_home, name='certificate_home'),
]