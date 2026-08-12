from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def resume_home(request):

    resume = None

    if request.method == "POST":

        resume = {
            "name": request.POST.get("name"),
            "email": request.POST.get("email"),
            "phone": request.POST.get("phone"),
            "education": request.POST.get("education"),
            "skills": request.POST.get("skills"),
            "projects": request.POST.get("projects"),
        }

    return render(
        request,
        "resume_builder.html",
        {
            "resume": resume
        }
    )