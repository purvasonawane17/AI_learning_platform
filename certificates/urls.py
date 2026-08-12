from django.urls import path
from .views import certificate_home


urlpatterns = [
    path("", certificate_home, name="certificate_home"),
]