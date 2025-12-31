from django.shortcuts import render
from .models import StudentInfo


def home_page(request):
    students = StudentInfo.objects.all()
    return render(request, 'home/index.html', {'students': students})
