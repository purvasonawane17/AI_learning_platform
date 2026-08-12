from django.urls import path
from .views import resume_home


urlpatterns = [
    path("", resume_home, name="resume_home"),
]