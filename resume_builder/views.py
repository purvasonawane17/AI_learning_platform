from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Resume


@login_required
def resume_home(request):

    resume, created = Resume.objects.get_or_create(
        user=request.user,
        defaults={
            "name": request.user.username,
            "email": request.user.email,
        }
    )

    if request.method == "POST":

        resume.name = request.POST.get("name", "").strip()
        resume.email = request.POST.get("email", "").strip()
        resume.phone = request.POST.get("phone", "").strip()
        resume.education = request.POST.get("education", "").strip()
        resume.skills = request.POST.get("skills", "").strip()
        resume.projects = request.POST.get("projects", "").strip()

        resume.save()

    return render(
        request,
        "resume_builder.html",
        {
            "resume": resume
        }
    )