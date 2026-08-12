from django.urls import path

from .views import (
    study_planner,
    complete_task,
    delete_task,
    planner_home
)

urlpatterns = [

    path(
        "",
        study_planner,
        name="study_planner"
    ),

    path(
        "complete/<int:task_id>/",
        complete_task,
        name="complete_task"
    ),

    path(
        "delete/<int:task_id>/",
        delete_task,
        name="delete_task"
    ),

    path(
        "home/",
        planner_home,
        name="planner_home"
    ),
]