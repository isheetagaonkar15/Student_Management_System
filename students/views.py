from django.shortcuts import render, redirect
from .models import Students

def home(request):
    students = Students.objects.all()

    return render(request, 'students/home.html', {
        'students': students
    })


def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        course = request.POST.get('course')

        Students.objects.create(
            name=name,
            email=email,
            phone=phone,
            age=age,
            course=course
        )

        return redirect('home')

    return render(request, 'students/add_student.html')
def edit_student(request, id):
    student = Students.objects.get(id=id)

    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.email = request.POST.get('email')
        student.phone = request.POST.get('phone')
        student.age = request.POST.get('age')
        student.course = request.POST.get('course')

        student.save()

        return redirect('home')

    return render(request, 'students/edit_student.html', {
        'student': student
    })

# Delete a student
def delete_student(request, id):

    student = Students.objects.get(id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('home')

    return render(request, 'students/delete_student.html', {
        'student': student
    })
