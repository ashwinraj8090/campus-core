from django.db import models

# # # # # Create your models here.
class Student(models.Model):
     sems = [
          (1,"1st sem"),
          (2,"2nd sem"),
          (3,"3rd sem"),
          (4,"4th sem"),
          (5,"5th sem"),
          (6,"6th sem"),
          (7,"7th sem"),
          (8,"8th sem")
     ]
     slno = models.IntegerField(unique=True)
     name = models.CharField(max_length=40)
     sem = models.IntegerField(choices=sems)
     course = models.CharField(max_length=20)

     def __str__(self):
          return self.name
