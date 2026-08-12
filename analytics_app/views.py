from django.contrib.auth.decorators import login_required
from django.shortcuts import render


@login_required
def analytics_dashboard(request):

    context = {
        "total_courses": 3,
        "completed_courses": 1,
        "quiz_attempts": 8,
        "average_score": 78,
        "learning_progress": 65,

        "python_progress": 80,
        "java_progress": 65,
        "dbms_progress": 45,

        "python_score": 85,
        "java_score": 72,
        "dbms_score": 60,
    }

    return render(
        request,
        "analytics.html",
        context
    )
