from django.contrib import admin
from .models import ContactSubmission
from .Student2 import Student
from .models import BookModel 

class BookModelAdmin(admin.ModelAdmin):
    list_display=('title', 'author')
# Register your models here.
admin.site.register(ContactSubmission)
admin.site.register(Student)
admin.site.register(BookModel,BookModelAdmin)