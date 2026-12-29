from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def student_list(request):
    search = request.GET.get('search', '')
    if search:
        students = Student.objects.filter(name__icontains=search)
    else:
        students = Student.objects.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        roll_no = request.POST.get('roll_no')
        course = request.POST.get('course')
        phone = request.POST.get('phone')
        Student.objects.create(name=name, roll_no=roll_no, course=course, phone=phone)
        return redirect('student_list')

    return render(request, 'students/student_list.html', {'students': students, 'search': search})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('student_list')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST.get('name')
        student.roll_no = request.POST.get('roll_no')
        student.course = request.POST.get('course')
        student.phone = request.POST.get('phone')
        student.save()
        return redirect('student_list')
    return render(request, 'students/edit_student.html', {'student': student})