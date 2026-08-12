from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import (
    Course,
    Enrollment,
    Quiz,
    QuizResult,
    TopicPerformance
)


# =========================
# COURSE LIST
# =========================

def course_list(request):

    courses = Course.objects.all()

    search = request.GET.get('search')

    if search:

        courses = courses.filter(
            title__icontains=search
        )

    return render(
        request,
        'courses.html',
        {
            'courses': courses,
            'search': search
        }
    )


# =========================
# COURSE DETAILS
# =========================

def course_detail(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    enrolled = False

    if request.user.is_authenticated:

        enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).exists()

    return render(
        request,
        'course_detail.html',
        {
            'course': course,
            'enrolled': enrolled
        }
    )


# =========================
# ENROLL
# =========================

@login_required
def enroll_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return render(
        request,
        'enrollment_success.html',
        {
            'course': course,
            'created': created
        }
    )


# =========================
# MY COURSES
# =========================

@login_required
def my_courses(request):

    enrollments = Enrollment.objects.filter(
        student=request.user
    ).select_related('course')

    return render(
        request,
        'my_courses.html',
        {
            'enrollments': enrollments
        }
    )


# =========================
# QUIZ
# =========================

@login_required
def quiz(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    questions = Quiz.objects.filter(
        course=course
    )

    if request.method == "POST":

        score = 0

        total_questions = questions.count()

        topic_data = {}

        for question in questions:

            selected_answer = request.POST.get(
                f"question_{question.id}"
            )

            if question.topic not in topic_data:

                topic_data[question.topic] = {
                    'correct': 0,
                    'total': 0
                }

            topic_data[question.topic]['total'] += 1

            if selected_answer == question.correct_answer:

                score += 1

                topic_data[
                    question.topic
                ]['correct'] += 1

        QuizResult.objects.create(
            student=request.user,
            course=course,
            score=score,
            total_questions=total_questions
        )

        for topic, data in topic_data.items():

            TopicPerformance.objects.create(
                student=request.user,
                course=course,
                topic=topic,
                correct_answers=data['correct'],
                total_questions=data['total']
            )

        return render(
            request,
            'quiz_result.html',
            {
                'course': course,
                'score': score,
                'total_questions': total_questions
            }
        )

    return render(
        request,
        'quiz.html',
        {
            'course': course,
            'questions': questions
        }
    )


# =========================
# PERFORMANCE
# =========================

@login_required
def performance(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    performances = TopicPerformance.objects.filter(
        student=request.user,
        course=course
    )

    return render(
        request,
        'performance.html',
        {
            'course': course,
            'performances': performances
        }
    )
    
# =========================
# AI RECOMMENDATIONS
# =========================

@login_required
def recommendations(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    performances = TopicPerformance.objects.filter(
        student=request.user,
        course=course
    )

    recommendations_list = []

    for performance in performances:

        total = performance.total_questions
        correct = performance.correct_answers

        if total > 0:
            percentage = int(
                (correct / total) * 100
            )
        else:
            percentage = 0

        if percentage < 50:

            level = "weak"

            message = (
                "You need to improve this topic. "
                "Revise the topic content and practice "
                "more questions."
            )

        elif percentage < 75:

            level = "medium"

            message = (
                "You are doing well, but more practice "
                "will help you improve your understanding."
            )

        else:

            level = "strong"

            message = (
                "Excellent performance! You have a strong "
                "understanding of this topic. Keep practicing."
            )

        recommendations_list.append({
            "topic": performance.topic,
            "correct": correct,
            "total": total,
            "percentage": percentage,
            "level": level,
            "message": message,
        })

    # Weak topics first
    recommendations_list.sort(
        key=lambda item: item["percentage"]
    )

    return render(
        request,
        "recommendations.html",
        {
            "course": course,
            "recommendations": recommendations_list,
        }
    )