from django.db import models
from django.contrib.auth.models import User
from courses.models import Course


class Topic(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='topics'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    content = models.TextField(default="")

    order = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.course.title} - {self.title}"
class TopicProgress(models.Model):

    student = models.ForeignKey(
        User, 
        on_delete=models.CASCADE
    )

    topic = models.ForeignKey(
        Topic,
        on_delete=models.CASCADE
    )

    completed = models.BooleanField(default=False)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.student.username} - {self.topic.title}"