from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class College(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Feedback(models.Model):
    # Links to the College in p2
    college = models.ForeignKey(College, on_delete=models.CASCADE, related_name='feedbacks')
    # Stores the student info coming from p1
    student_id = models.IntegerField()
    student_name = models.CharField(max_length=100)
    # Rating from 1 to 5
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student_name} -> {self.college.name} ({self.rating}/5)"