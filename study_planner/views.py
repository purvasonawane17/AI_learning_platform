from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import StudyTask


@login_required
def study_planner(request):

    if request.method == "POST":

        title = request.POST.get("title", "").strip()
        description = request.POST.get("description", "").strip()
        study_date = request.POST.get("study_date")
        study_time = request.POST.get("study_time")

        if title and study_date:

            StudyTask.objects.create(
                student=request.user,
                title=title,
                description=description,
                study_date=study_date,
                study_time=study_time if study_time else None
            )

        return redirect("study_planner")

    tasks = StudyTask.objects.filter(
        student=request.user
    ).order_by(
        "completed",
        "study_date",
        "study_time"
    )

    return render(
        request,
        "study_planner.html",
        {
            "tasks": tasks
        }
    )


@login_required
def complete_task(request, task_id):

    task = get_object_or_404(
        StudyTask,
        id=task_id,
        student=request.user
    )

    task.completed = True
    task.save()

    return redirect("study_planner")


@login_required
def delete_task(request, task_id):

    task = get_object_or_404(
        StudyTask,
        id=task_id,
        student=request.user
    )

    task.delete()

    return redirect("study_planner")

from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def planner_home(request):

    return render(
        request,
        'study_planner.html'
    )

