from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


def student_list(request):

    search = request.GET.get('q', '')

    students = Student.objects.all()

    if search:
        students = students.filter(name__icontains=search)

    error = ''

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        roll_no = request.POST.get('roll_no', '').strip()
        course = request.POST.get('course', '').strip()
        phone = request.POST.get('phone', '').strip()

        # Check duplicate roll number
        if Student.objects.filter(roll_no=roll_no).exists():

            error = 'This Roll Number already exists. Please enter a different Roll Number.'

        else:

            Student.objects.create(
                name=name,
                roll_no=roll_no,
                course=course,
                phone=phone
            )

            return redirect('student_list')

    context = {
        'students': students,
        'search': search,
        'error': error
    }

    return render(request, 'students/student_list.html', context)


def delete_student(request, id):

    student = get_object_or_404(Student, id=id)

    student.delete()

    return redirect('student_list')


def edit_student(request, id):

    student = get_object_or_404(Student, id=id)

    error = ''

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        roll_no = request.POST.get('roll_no', '').strip()
        course = request.POST.get('course', '').strip()
        phone = request.POST.get('phone', '').strip()

        # Check duplicate roll number excluding current student
        if Student.objects.filter(roll_no=roll_no).exclude(id=id).exists():

            error = 'This Roll Number already belongs to another student.'

        else:

            student.name = name
            student.roll_no = roll_no
            student.course = course
            student.phone = phone

            student.save()

            return redirect('student_list')

    return render(
        request,
        'students/edit_student.html',
        {
            'student': student,
            'error': error
        }
    )