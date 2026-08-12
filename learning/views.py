from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from courses.models import Course
from .models import Topic, TopicProgress


@login_required
def learning_home(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    topics = Topic.objects.filter(
        course=course
    ).order_by('order')

    total_topics = topics.count()

    completed_topics = TopicProgress.objects.filter(
        student=request.user,
        topic__course=course,
        completed=True
    ).count()

    if total_topics > 0:
        progress_percentage = int(
            (completed_topics / total_topics) * 100
        )
    else:
        progress_percentage = 0

    completed_topic_ids = TopicProgress.objects.filter(
        student=request.user,
        topic__course=course,
        completed=True
    ).values_list(
        'topic_id',
        flat=True
    )

    return render(
        request,
        'learning.html',
        {
            'course': course,
            'topics': topics,
            'total_topics': total_topics,
            'completed_topics': completed_topics,
            'progress_percentage': progress_percentage,
            'completed_topic_ids': completed_topic_ids,
        }
    )


@login_required
def topic_detail(request, topic_id):

    topic = get_object_or_404(
        Topic,
        id=topic_id
    )

    progress, created = TopicProgress.objects.get_or_create(
        student=request.user,
        topic=topic
    )

    return render(
        request,
        'topic_detail.html',
        {
            'topic': topic,
            'progress': progress,
        }
    )


@login_required
def topic_complete(request, topic_id):

    topic = get_object_or_404(
        Topic,
        id=topic_id
    )

    progress, created = TopicProgress.objects.get_or_create(
        student=request.user,
        topic=topic
    )

    progress.completed = True
    progress.completed_at = timezone.now()
    progress.save()

    return redirect(
        'learning_home',
        course_id=topic.course.id
    )