 
from django.db import models
class ContactSubmission(models.Model):
    name =models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField()
    createdAt = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name
    
class BookModel(models.Model):
    title =models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    publication_year = models.IntegerField()
    def __str__(self):
        return self.title
# Create your models here.
 
 

