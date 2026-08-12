from django.contrib import admin
from .models import Course, Enrollment,  Quiz, QuizResult, TopicPerformance

admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Quiz)
admin.site.register(QuizResult)
admin.site.register(TopicPerformance)