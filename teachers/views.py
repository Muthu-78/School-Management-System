from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from home_auth.models import Teacher as BaseTeacher
from .models import TeacherDetail







from django.shortcuts import render, get_object_or_404, redirect
from .models import TeacherDetail
from subjects.models import Subject
from django.contrib import messages



#------S T U D E N T ----O N L Y------S E E ------P A G E S------#

# def steachers_list(request):
#     teachers = TeacherDetail.objects.all()
#     return render(request, 'student-only/steachers.html', {'teachers': teachers})













# Teacher List

# # @teacher_required
# def teacher_dashboard(request):
#     return render(request,"teachers/teacher-dashboard.html")


# @login_required
def teachers_list(request):
    teachers = TeacherDetail.objects.all()
    return render(request, 'teachers/teachers.html', {'teachers': teachers})

from home_auth.models import Teacher
# Teacher Details
def view_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, teacher_id=teacher_id)
    
    context = {
        'teacher': teacher
    }
    return render(request, "teachers/teacher-details.html", context)


# Add Teacher
from django.shortcuts import render, redirect
from subjects.models import Subject
from .models import TeacherDetail
# Edit Teacher


# @login_required
# @admin_or_teacher_required
def add_teacher(request):
    all_subjects = Subject.objects.all()  # Fetch all subjects

    if request.method == 'POST':
        teacher = TeacherDetail.objects.create(
            teacher_id=request.POST['teacher_id'],
            name=request.POST['name'],
            class_assigned=request.POST['class_assigned'],
            section=request.POST['section'],
            gender=request.POST['gender'],
            mobile_number=request.POST['mobile_number'],
            address=request.POST['address'],
        )
        selected_subjects = request.POST.getlist('subjects')
        teacher.subjects.set(selected_subjects)
        teacher.save()
        return redirect('teachers')

    # Pass the CLASS_CHOICES and SECTION_CHOICES to template
    context = {
        'all_subjects': all_subjects,
        'teacher_class_choices': TeacherDetail.CLASS_CHOICES,
        'teacher_section_choices': TeacherDetail.SECTION_CHOICES
    }
    return render(request, 'teachers/add-teacher.html', context)


# @login_required
# @admin_or_teacher_required
def edit_teacher(request, id):
    teacher = get_object_or_404(TeacherDetail, id=id)
    all_subjects = Subject.objects.all()
    
    if request.method == "POST":
        teacher.teacher_id = request.POST.get('teacher_id')
        teacher.name = request.POST.get('name')
        teacher.class_assigned = request.POST.get('class_assigned')
        teacher.section = request.POST.get('section')
        teacher.gender = request.POST.get('gender')
        teacher.mobile_number = request.POST.get('mobile_number')
        teacher.address = request.POST.get('address')
        subjects = request.POST.getlist('subjects')
        teacher.subjects.set(subjects)
        teacher.save()
        
        # Redirect to the teachers list page
        return redirect('teachers')
    
    return render(request, 'teachers/edit-teacher.html', {'teacher': teacher, 'all_subjects': all_subjects})



# @login_required
# @admin_or_teacher_required
def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(TeacherDetail, id=teacher_id)
    teacher_name = teacher.name
    teacher.delete()
    # Add a Django message
    messages.success(request, f"Teacher '{teacher_name}' deleted successfully!")
    return redirect('teachers')


from django.shortcuts import render, redirect
from django.contrib import messages
from .models import TeacherDetail
from subjects.models import Subject


# @login_required
# @admin_required
def add_teacheri(request):
    subjects = Subject.objects.all()  # Fetch all subjects for the select field

    if request.method == 'POST':
        # Get all form data
        teacher_id = request.POST.get('teacher_id')
        name = request.POST.get('name')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        mobile_number = request.POST.get('mobile_number')
        email = request.POST.get('email')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        zip_code = request.POST.get('zip_code')
        country = request.POST.get('country')
        class_assigned = request.POST.get('class_assigned')
        section = request.POST.get('section')
        joining_date = request.POST.get('joining_date')
        qualification = request.POST.get('qualification')
        experience = request.POST.get('experience')
        username = request.POST.get('username')
        password = request.POST.get('password')
        image = request.FILES.get('image')  # Get the uploaded image file

        # Get multiple subjects (ManyToMany)
        selected_subjects = request.POST.getlist('subjects')

        # Create Teacher object
        teacher = TeacherDetail(
            teacher_id=teacher_id,
            name=name,
            gender=gender,
            dob=dob if dob else None,
            mobile_number=mobile_number,
            email=email if email else None,
            address=address,
            city=city if city else None,
            state=state if state else None,
            zip_code=zip_code if zip_code else None,
            country=country if country else None,
            class_assigned=class_assigned,
            section=section,
            joining_date=joining_date if joining_date else None,
            qualification=qualification if qualification else None,
            experience=experience if experience else None,
            username=username if username else None,
            password=password if password else None,
            image=image
        )
        teacher.save()  # Save first before adding ManyToMany

        # Add subjects
        if selected_subjects:
            teacher.subjects.set(selected_subjects)

        messages.success(request, f"Teacher {teacher.name} added successfully!")
        return redirect('teachers')  # Redirect to teacher list page

    return render(request, 'teachers/add-teacher-details.html', {'subjects': subjects})
