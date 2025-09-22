from urllib import request
from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from django.http import HttpResponseForbidden

from .models import *
from django.contrib import messages
from django.utils.text import slugify
from home_auth.decorators import *
from django.contrib.auth.decorators import login_required



# def sstudent_details(request):
#     return render(request,'student-only/sstudent-details.html')




# def sadd_student(request):
#     if request.method == "POST":
#         # --- Student Data ---
#         first_name = request.POST.get('first_name')
#         last_name = request.POST.get('last_name')
#         student_id = request.POST.get('student_id')
#         gender = request.POST.get('gender')
#         date_of_birth = request.POST.get('date_of_birth')
#         student_class = request.POST.get('student_class')
#         religion = request.POST.get('religion')
#         joining_date = request.POST.get('joining_date')
#         mobile_number = request.POST.get('mobile_number')
#         admission_number = request.POST.get('admission_number')
#         section = request.POST.get('section')
#         student_image = request.FILES.get('student_image')  # ✅ fixed typo (FILES.get)

#         # --- Parent Data ---
#         father_name = request.POST.get('father_name')
#         father_occupation = request.POST.get('father_occupation')
#         father_mobile = request.POST.get('father_mobile')
#         father_email = request.POST.get('father_email')
#         mother_name = request.POST.get('mother_name')
#         mother_occupation = request.POST.get('mother_occupation')
#         mother_mobile = request.POST.get('mother_mobile')
#         mother_email = request.POST.get('mother_email')
#         present_address = request.POST.get('present_address')
#         permanent_address = request.POST.get('permanent_address')
       
#         # --- Save Parent ---
#         parent = Parent.objects.create(
#             father_name=father_name,
#             father_occupation=father_occupation,
#             father_mobile=father_mobile,
#             father_email=father_email,
#             mother_name=mother_name,
#             mother_occupation=mother_occupation,
#             mother_mobile=mother_mobile,
#             mother_email=mother_email,
#             present_address=present_address,
#             permanent_address=permanent_address,
#         )
    
#         # --- Save Student ---
#         student = Student.objects.create(
#             first_name=first_name,
#             last_name=last_name,
#             student_id=student_id,
#             gender=gender,
#             date_of_birth=date_of_birth,
#             student_class=student_class,
#             religion=religion,
#             joining_date=joining_date,
#             mobile_number=mobile_number,
#             admission_number=admission_number,
#             section=section,
#             student_image=student_image,
#             parent=parent,
#         )

#         messages.success(request, "Student added successfully")
#         return redirect("student_list")  # ✅ better to redirect after POST

#     # If GET request → just show the empty form
#     return render(request, "student-only/sadd-student.html")










def add_student(request):
    if request.method == "POST":
        # --- Student Data ---
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        student_id = request.POST.get('student_id')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        student_class = request.POST.get('student_class')
        religion = request.POST.get('religion')
        joining_date = request.POST.get('joining_date')
        mobile_number = request.POST.get('mobile_number')
        admission_number = request.POST.get('admission_number')
        section = request.POST.get('section')
        student_image = request.FILES.get('student_image')  # ✅ fixed typo (FILES.get)

        # --- Parent Data ---
        father_name = request.POST.get('father_name')
        father_occupation = request.POST.get('father_occupation')
        father_mobile = request.POST.get('father_mobile')
        father_email = request.POST.get('father_email')
        mother_name = request.POST.get('mother_name')
        mother_occupation = request.POST.get('mother_occupation')
        mother_mobile = request.POST.get('mother_mobile')
        mother_email = request.POST.get('mother_email')
        present_address = request.POST.get('present_address')
        permanent_address = request.POST.get('permanent_address')
       
        # --- Save Parent ---
        parent = Parent.objects.create(
            father_name=father_name,
            father_occupation=father_occupation,
            father_mobile=father_mobile,
            father_email=father_email,
            mother_name=mother_name,
            mother_occupation=mother_occupation,
            mother_mobile=mother_mobile,
            mother_email=mother_email,
            present_address=present_address,
            permanent_address=permanent_address,
        )
    
        # --- Save Student ---
        student = Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            student_id=student_id,
            gender=gender,
            date_of_birth=date_of_birth,
            student_class=student_class,
            religion=religion,
            joining_date=joining_date,
            mobile_number=mobile_number,
            admission_number=admission_number,
            section=section,
            student_image=student_image,
            parent=parent,
        )

        messages.success(request, "Student added successfully")
        return redirect("student_list")  # ✅ better to redirect after POST

    # If GET request → just show the empty form
    return render(request, "students/add-student.html")



def student_list(request):
    student_list=Student.objects.select_related('parent').all()
    context={
        'student_list':student_list
    }

    return render(request,"students/students.html", context)


def Student_list(request):
    student_list=Student.objects.select_related('parent').all()
    context={
        'student_list':student_list
    }

    return render(request,"students/Sstudents.html", context)



from django.shortcuts import render, get_object_or_404, redirect
from .models import Student, Parent

def edit_student(request, slug):
    student = get_object_or_404(Student, slug=slug)

    if request.method == 'POST':
        # ----- 1️⃣ Handle Parent -----
        if student.parent is None:
            # Create new parent if not exists
            parent = Parent.objects.create(
                father_name=request.POST.get('father_name', ''),
                father_occupation=request.POST.get('father_occupation', ''),
                father_mobile=request.POST.get('father_mobile', ''),
                father_email=request.POST.get('father_email', ''),
                mother_name=request.POST.get('mother_name', ''),
                mother_occupation=request.POST.get('mother_occupation', ''),
                mother_email=request.POST.get('mother_email', ''),
                mother_mobile=request.POST.get('mother_mobile', ''),
                present_address=request.POST.get('present_address', ''),
                permanent_address=request.POST.get('permanent_address', '')
            )
            student.parent = parent
        else:
            # Update existing parent
            parent = student.parent
            parent.father_name = request.POST.get('father_name', parent.father_name)
            parent.father_occupation = request.POST.get('father_occupation', parent.father_occupation)
            parent.father_mobile = request.POST.get('father_mobile', parent.father_mobile)
            parent.father_email = request.POST.get('father_email', parent.father_email)
            parent.mother_name = request.POST.get('mother_name', parent.mother_name)
            parent.mother_occupation = request.POST.get('mother_occupation', parent.mother_occupation)
            parent.mother_email = request.POST.get('mother_email', parent.mother_email)
            parent.mother_mobile = request.POST.get('mother_mobile', parent.mother_mobile)
            parent.present_address = request.POST.get('present_address', parent.present_address)
            parent.permanent_address = request.POST.get('permanent_address', parent.permanent_address)
            parent.save()

        # ----- 2️⃣ Handle Student -----
        student.first_name = request.POST.get('first_name', student.first_name)
        student.last_name = request.POST.get('last_name', student.last_name)
        student.email = request.POST.get('email', student.email)
        student.gender = request.POST.get('gender', student.gender)
        student.date_of_birth = request.POST.get('date_of_birth', student.date_of_birth)
        student.student_class = request.POST.get('student_class', student.student_class)
        student.section = request.POST.get('section', student.section)
        student.mobile_number = request.POST.get('mobile_number', student.mobile_number)
        student.admission_number = request.POST.get('admission_number', student.admission_number)
        student.religion = request.POST.get('religion', student.religion)
        student.joining_date = request.POST.get('joining_date', student.joining_date)
        # handle student image if uploaded
        if 'student_image' in request.FILES:
            student.student_image = request.FILES['student_image']
        student.save()

        return redirect('student_list')

    # ----- GET request -----
    return render(request, 'students/edit-student.html', {
        'student': student,
        'parent': student.parent  # may be None, your template should handle it
    })


from student.models import Student

def view_student(request,student_id):
    student=get_object_or_404(Student,student_id=student_id)
    context={
        'student':student
    }
    return render (request,"students/student-details.html",context)






def delete_student(request,slug):
    if request.method=="Post":
        student=get_object_or_404(Student,slug=slug)
        student_name=f"{student.first_name} {student.last_name} "
        student.delete()
        return redirect('student_list')
    return HttpResponseForbidden()

