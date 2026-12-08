from django.db import models

# Create your models here.
class College(models.Model):
    name = models.CharField(max_length = 200)
    code = models.CharField(max_length = 50,unique = True)
    location = models.CharField(max_length = 200)

    def __str__(self):
        return self.name
