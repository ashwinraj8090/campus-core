from django.db import models

class Courses(models.Model):
    name = models.CharField(max_length=40)
    spec = models.CharField(max_length=60)
    fee = models.IntegerField()
    accr = models.BooleanField()

    def __str__(self):
        return self.name
