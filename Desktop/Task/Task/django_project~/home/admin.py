from django.contrib import admin
from .models import StudentInfo


@admin.register(StudentInfo)
class StudentInfoAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'university_id', 'age', 'date_of_birth')
    search_fields = ('full_name', 'university_id')
    # university_id
