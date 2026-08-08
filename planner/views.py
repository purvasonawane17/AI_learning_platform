from django.shortcuts import render, redirect
from .models import Task


def planner_home(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        due_date = request.POST.get('due_date')

        if title and due_date:
            Task.objects.create(
                title=title,
                description=description,
                due_date=due_date
            )

        return redirect('planner_home')

    tasks = Task.objects.order_by('completed', 'due_date')

    return render(
        request,
        'planner/planner.html',
        {'tasks': tasks}
    )
