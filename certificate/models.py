from django.db import models


class Certificate(models.Model):
    learner_name = models.CharField(max_length=100)
    course_name = models.CharField(max_length=200)
    certificate_id = models.CharField(max_length=50, unique=True)
    issue_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.learner_name} - {self.course_name}"