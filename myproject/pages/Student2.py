from django.db import models
class Student(models.Model):
    name =models.CharField(max_length=150)
    student_id = models.IntegerField()
    date_of_Birth = models.DateField ()
    is_enrolled = models.BooleanField(default=True)
    def __str__(self):
        return self.name



    #Add a date_of_birth field (a date, not a datetime) and a is_enrolled field that should be True by default.