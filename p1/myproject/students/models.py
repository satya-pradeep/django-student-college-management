from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    code = models.CharField(max_length=10, null=True, blank=True)

    def __str__(self):
        return self.name

class College(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    location = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'colleges_college'
