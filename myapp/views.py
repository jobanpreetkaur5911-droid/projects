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

def add_student(request):
    
    if request.method == 'POST':
        name = request.POST.get('name')
        roll = request.POST.get('roll_number')
        email = request.POST.get('email')
        course = request.POST.get('course')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        admission_date = request.POST.get('admission_date')

        # Save data into database
        Student.objects.create(
            name=name,
            roll_number=roll,
            email=email,
            course=course,
            phone=phone,
            address=address,
            admission_date=admission_date
        )

        return redirect('view_students')   # redirect to view page

    return render(request, 'students/add_student.html')
    
