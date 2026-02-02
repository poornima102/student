from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def students_list(request):
    students = [
        {'name': 'Riya', 'grade': 'A', 'passed': True},
        {'name': 'Amit', 'grade': 'B', 'passed': False},
        {'name': 'Neha', 'grade': 'A+', 'passed': True},
    ]

    return render(request, 'students.html', {
        'students': students
    })
