from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render
from student.models import Student
from home_auth.decorators import *

    

from django.contrib.auth.decorators import login_required

# @login_required
# @admin_or_teacher_required
def  index(request):
    student_count = Student.objects.count()  # fetch total students
    context = {
        "student_count": student_count
    }
    return render(request, "school/index.html", context)
    



# @login_required
def inbox(request):
    return render(request,"school/inbox.html")

from django.shortcuts import render, get_object_or_404
from home_auth.models import Teacher 
from teachers.models import TeacherDetail as BaseTeacher

def teacher_profile(request, id):
    # Fetch teacher object by ID
    teacher = get_object_or_404(Teacher, pk=id)

    context = {
        'teacher': teacher,
    }
    return render(request, 'school/profile.html', context)


def teacher_dashboard(request):
    teacher_id = request.session.get('teacher_id')
    teacher_name = None
    if teacher_id:
        teacher = Teacher.objects.get(teacher_id=teacher_id)
        teacher_name = teacher.name
    return render(request, 'authentication/teacher-dashboard.html', {'teacher_name': teacher_name})

