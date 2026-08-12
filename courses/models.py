from django.db import models


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=100)
    level = models.CharField(max_length=50)
    duration = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Enrollment(models.Model):
    student = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    enrolled_at = models.DateTimeField(auto_now_add=True)

    progress = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student.username} - {self.course.title}" 
    
class Quiz(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    question = models.TextField()

    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)

    correct_answer = models.CharField(max_length=200)

    topic = models.CharField(max_length=100)

    def __str__(self):
        return self.question
    
class QuizResult(models.Model):
    student = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()

    total_questions = models.IntegerField()

    completed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.course.title}" 
class TopicPerformance(models.Model):
    student = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    topic = models.CharField(max_length=100)

    correct_answers = models.IntegerField(default=0)

    total_questions = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.student.username} - {self.topic}"              