from django.db import models
class Student(models.Model):
    name =models.CharField(max_length=150)
    student_id = models.IntegerField()
    def __str__(self):
        return self.name