from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

# CREATE
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        roll = request.POST['roll']
        Student.objects.create(name=name, email=email, department=department, roll=roll)
        return redirect('student_list')
    return render(request, 'add_student.html')

# UPDATE
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.department = request.POST['department']
        student.roll = request.POST['roll']
        student.save()
        return redirect('student_list')
    return render(request, 'edit_student.html', {'student': student})

# DELETE
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')