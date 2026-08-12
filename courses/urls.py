from django.urls import path

from .views import (
    course_list,
    course_detail,
    enroll_course,
    my_courses,
    quiz,
    performance,
    recommendations
)


urlpatterns = [

    path(
        '',
        course_list,
        name='course_list'
    ),

    path(
        'my-courses/',
        my_courses,
        name='my_courses'
    ),

    path(
        '<int:course_id>/',
        course_detail,
        name='course_detail'
    ),

    path(
        '<int:course_id>/enroll/',
        enroll_course,
        name='enroll_course'
    ),

    path(
        '<int:course_id>/quiz/',
        quiz,
        name='quiz'
    ),

    path(
        '<int:course_id>/performance/',
        performance,
        name='performance'
    ),
    
    path(
        '<int:course_id>/recommendations/',
        recommendations,
        name='recommendations'
    ),
]