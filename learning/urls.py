from django.urls import path
from . import views


urlpatterns = [

    # Course Learning Page
    path(
        '<int:course_id>/',
        views.learning_home,
        name='learning_home'
    ),

    # Individual Topic
    path(
        'topic/<int:topic_id>/',
        views.topic_detail,
        name='topic_detail'
    ),

    # Complete Topic
    path(
        'topic/<int:topic_id>/complete/',
        views.topic_complete,
        name='topic_complete'
    ),

]