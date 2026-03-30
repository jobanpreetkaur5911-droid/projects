from django.shortcuts import render, redirect
from .models import Student

def home(request):
    students = Student.objects.all()
    return render(request,'home.html',{'students':students})


def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        course = request.POST['course']
        age = request.POST['age']

        Student.objects.create(
            name=name,
            email=email,
            course=course,
            age=age
        )

        return redirect('/')

    return render(request,'add_students.html')

def view_students(request):
    students = Student.object.all()
    return render(request,'view_students.html',{'students':students})
    
