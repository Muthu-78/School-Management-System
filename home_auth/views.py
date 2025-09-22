# views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TeacherRegistrationForm
# FIXED: Import TeacherDetail correctly
from teachers.models import TeacherDetail
# FIXED: Import Student from student app, not management app
from student.models import Student
from .forms import StudentRegistrationForm
from django.contrib.auth.hashers import make_password
from .models import *

def combined_registration(request):
    teacher_form = TeacherRegistrationForm()
    student_form = StudentRegistrationForm()

    if request.method == "POST":
        if "register_teacher" in request.POST:
            teacher_form = TeacherRegistrationForm(request.POST)
            if teacher_form.is_valid():
                teacher = teacher_form.save(commit=False)
                teacher.password = make_password(teacher_form.cleaned_data['password'])
                teacher.is_verified = False
                teacher.save()
                messages.success(request, "Teacher registered successfully! Wait for admin verification.",extra_tags='teacher' )
                return redirect('combined_registration')
        elif "register_student" in request.POST:
            student_form = StudentRegistrationForm(request.POST)
            if student_form.is_valid():
                student = student_form.save(commit=False)
                student.password = make_password(student_form.cleaned_data['password'])
                student.is_verified = False
                student.save()
                messages.success(request, "Student registered successfully! Wait for Admin & Teacher verification.",extra_tags='student',)
                return redirect('combined_registration')

    context = {
        "teacher_form": teacher_form,
        "student_form": student_form,
    }
    return render(request, "authentication/Registerr.html", context)



# views.py

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TeacherLoginForm, StudentLoginForm
from teachers.models import TeacherDetail
from student.models import Student
from django.contrib.auth.hashers import check_password

def combined_login(request):
    teacher_form = TeacherLoginForm()
    student_form = StudentLoginForm()

    if request.method == "POST":

        # -------------------- Teacher Login --------------------
        if "login_teacher" in request.POST:
            teacher_form = TeacherLoginForm(request.POST)
            if teacher_form.is_valid():
                teacher_id = teacher_form.cleaned_data['teacher_id']
                email = teacher_form.cleaned_data['email']
                password = teacher_form.cleaned_data['password']

                try:
                    teacher = Teacher.objects.get(
                        teacher_id=teacher_id,
                        email=email
                    )

                    if not teacher.is_verified:
                        messages.error(request, "Your account is not verified by admin.", extra_tags='teacher')
                    elif check_password(password, teacher.password):
                        request.session['teacher_id'] =teacher.teacher_id
                        messages.success(request, f"Welcome {teacher.name}!", extra_tags='teacher')
                        return redirect('teacher_dashboard')
                    else:
                        messages.error(request, "Incorrect password.", extra_tags='teacher')

                except TeacherDetail.DoesNotExist:
                    messages.error(request, "Invalid Teacher ID or Email.", extra_tags='teacher')


        # -------------------- Student Login --------------------
        elif "login_student" in request.POST:
            student_form = StudentLoginForm(request.POST)
            if student_form.is_valid():
                student_id = student_form.cleaned_data['student_id']
                email = student_form.cleaned_data['email']
                password = student_form.cleaned_data['password']

                try:
                    student = Student.objects.get(student_id=student_id, email=email)
                    if not student.is_verified:
                        messages.error(request, "Your account is not verified by admin.", extra_tags='student')
                    elif check_password(password, student.password):
                        request.session['student_id'] = student.id
                        messages.success(request, f"Welcome {student.first_name}!", extra_tags='student')
                        return redirect('student_dashboard')
                    else:
                        messages.error(request, "Incorrect password.", extra_tags='student')

                except Student.DoesNotExist:
                    messages.error(request, "Invalid Student ID or Email.", extra_tags='student')


    context = {
        "teacher_form": teacher_form,
        "student_form": student_form,
    }
    return render(request, "authentication/login.html", context)





from django.contrib import messages
from django.shortcuts import redirect

# -------- Teacher Logout --------
def teacher_logout(request):
    if 'teacher_id' in request.session:
        del request.session['teacher_id']
        messages.success(request, "You have been logged out successfully (Teacher).")
    else:
        messages.info(request, "You were not logged in as Teacher.")
    return redirect('combined_login')




# FIXED: Corrected import statements for student dashboard
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from datetime import date, timedelta
from django.db.models import Sum, Count, Q

# FIXED: Import models from correct locations
from student.models import Student  # Student is in student app
from management.models import (    # Other models are in management app
    TimeTable, Event, Exam, Holiday, 
    FeeCollection, Book, 
)
from others.models import Transport,Hostel
from subjects.models import Subject  # Subject is in subjects app

def student_dashboard(request):
    # Get student using session (your existing authentication method)
    student_id = request.session.get('student_id')
    student_name = None
    
    if not student_id:
        # If no session, render basic template with just student_name
        return render(request, 'authentication/student-dashboard.html', {'student_name': student_name})
    
    try:
        # Get student object using your session-based method
        student = Student.objects.get(id=student_id)
        student_name = student.first_name + " " + student.last_name
        
        # Get today's date
        today = timezone.now().date()
        
        # Get today's schedule for the student's class
        today_schedule = TimeTable.objects.filter(
            class_name=student.student_class,
            section=student.section,
            date=today
        ).order_by('start_time')
        
        # Get enrolled subjects count for student's class
        enrolled_subjects_count = Subject.objects.filter(
            class_number=student.student_class
        ).count()
        
        # Get upcoming exams for student's class
        upcoming_exams = Exam.objects.filter(
            class_name=student.student_class,
            event_date__gte=today
        ).order_by('event_date')[:5]
        
        upcoming_exams_count = upcoming_exams.count()
        
        # Get pending fees for this specific student
        pending_fees_qs = FeeCollection.objects.filter(
            student_id=student.student_id
        )
        
        # Calculate pending fees (adjust logic as needed for your fee structure)
        pending_fees = pending_fees_qs.aggregate(total=Sum('amount'))['total'] or 0
        
        # Get upcoming events
        upcoming_events = Event.objects.filter(
            start_datetime__date__gte=today,
            status__in=['upcoming', 'ongoing']
        ).order_by('start_datetime')[:5]
        
        upcoming_events_count = upcoming_events.count()
        
        # Get recent events (last 30 days)
        thirty_days_ago = today - timedelta(days=30)
        recent_events = Event.objects.filter(
            start_datetime__date__gte=thirty_days_ago,
            start_datetime__date__lte=today
        ).order_by('-start_datetime')[:5]
        
        # Get upcoming holidays
        upcoming_holidays = Holiday.objects.filter(
            start_date__gte=today
        ).order_by('start_date')[:5]
        
        # Prepare comprehensive context
        context = {
            'student_name': student_name,              # Your original functionality preserved
            'student': student,                        # Full student object for enhanced features
            'today_schedule': today_schedule,
            'enrolled_subjects_count': enrolled_subjects_count,
            'upcoming_exams': upcoming_exams,
            'upcoming_exams_count': upcoming_exams_count,
            'pending_fees': pending_fees,
            'upcoming_events': upcoming_events,
            'upcoming_events_count': upcoming_events_count,
            'recent_events': recent_events,
            'upcoming_holidays': upcoming_holidays,
        }
        
    except Student.DoesNotExist:
        # If student not found in database, fall back to basic functionality
        context = {'student_name': student_name}
        
    except Exception as e:
        # Handle any other errors gracefully - log the error and continue
        print(f"Error in student dashboard: {e}")
        context = {'student_name': student_name}
    
    return render(request, 'authentication/student-dashboard.html', context)

# Enhanced teacher dashboard view for home_auth/views.py

from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from datetime import date, timedelta
from django.db.models import Count, Q

# Import models from correct locations
from home_auth.models import Teacher
from teachers.models import TeacherDetail
from student.models import Student
from management.models import TimeTable, Event, Exam, Holiday
from subjects.models import Subject

def teacher_dashboard(request):
    # Get teacher using session (your existing authentication method)
    teacher_id = request.session.get('teacher_id')
    teacher_name = None
    
    if not teacher_id:
        # If no session, render basic template with just teacher_name
        return render(request, 'authentication/teacher-dashboard.html', {'teacher_name': teacher_name})
    
    try:
        # Get teacher object using your existing session-based method
        teacher = Teacher.objects.get(teacher_id=teacher_id)
        teacher_name = teacher.name
        
        # Try to get teacher details (if exists)
        teacher_detail = None
        try:
            teacher_detail = TeacherDetail.objects.get(teacher=teacher)
        except TeacherDetail.DoesNotExist:
            teacher_detail = None
        
        # Get today's date
        today = timezone.now().date()
        
        # Get today's schedule for this teacher
        today_schedule = TimeTable.objects.filter(
            teacher_id=teacher.teacher_id,
            date=today
        ).order_by('start_time')
        
        today_classes_count = today_schedule.count()
        
        # Get teacher's assigned classes and students (if teacher_detail exists)
        assigned_classes_count = 0
        total_students = 0
        subjects_taught_count = 0
        
        if teacher_detail:
            # Count distinct classes this teacher teaches
            assigned_classes = TimeTable.objects.filter(
                teacher_id=teacher.teacher_id
            ).values('class_name', 'section').distinct()
            assigned_classes_count = assigned_classes.count()
            
            # Count students in teacher's assigned classes
            for class_info in assigned_classes:
                class_students = Student.objects.filter(
                    student_class=class_info['class_name'],
                    section=class_info['section']
                ).count()
                total_students += class_students
            
            # Count subjects taught by this teacher
            subjects_taught_count = teacher_detail.subjects.count()
        
        # Get upcoming exams that this teacher might be involved with
        upcoming_exams = []
        if teacher_detail:
            # Get exams for subjects this teacher teaches
            teacher_subjects = teacher_detail.subjects.values_list('name', flat=True)
            upcoming_exams = Exam.objects.filter(
                subject__in=teacher_subjects,
                event_date__gte=today
            ).order_by('event_date')[:5]
        
        # Get recent activities (you can customize this based on your needs)
        recent_activities = []
        
        # Calculate teaching progress (you can customize this logic)
        total_scheduled_classes = TimeTable.objects.filter(
            teacher_id=teacher.teacher_id,
            date__lte=today
        ).count()
        
        completed_classes = TimeTable.objects.filter(
            teacher_id=teacher.teacher_id,
            date__lt=today
        ).count()
        
        teaching_progress = 0
        if total_scheduled_classes > 0:
            teaching_progress = round((completed_classes / total_scheduled_classes) * 100)
        
        # Get upcoming events
        upcoming_events = Event.objects.filter(
            start_datetime__date__gte=today,
            status__in=['upcoming', 'ongoing']
        ).order_by('start_datetime')[:5]
        
        # Prepare comprehensive context
        context = {
            'teacher_name': teacher_name,                    # Your original functionality preserved
            'teacher': teacher,                              # Full teacher object
            'teacher_detail': teacher_detail,                # Teacher detail object (if exists)
            'today_schedule': today_schedule,
            'assigned_classes_count': assigned_classes_count,
            'total_students': total_students,
            'subjects_taught_count': subjects_taught_count,
            'today_classes_count': today_classes_count,
            'upcoming_exams': upcoming_exams,
            'recent_activities': recent_activities,
            'total_scheduled_classes': total_scheduled_classes,
            'completed_classes': completed_classes,
            'teaching_progress': teaching_progress,
            'upcoming_events': upcoming_events,
            'teacher_name': teacher.name,
        }
        
    except Teacher.DoesNotExist:
        # If teacher not found in database, fall back to basic functionality
        context = {'teacher_name': teacher_name}
        
    except Exception as e:
        # Handle any other errors gracefully - log the error and continue
        print(f"Error in teacher dashboard: {e}")
        context = {'teacher_name': teacher_name}
    
    return render(request, 'authentication/teacher-dashboard.html', context)



from django.shortcuts import render, redirect
from django.contrib import messages
from home_auth.models import Teacher
from student.models import Student

# Prefixes
TEACHER_PREFIX = "BAVTID"
STUDENT_PREFIX = "BAVSID"

def verification_pending(request):
    # -------------------- Admin check --------------------
    if not request.session.get('teacher_id') or not Teacher.objects.get(teacher_id=request.session['teacher_id']).is_admin:
        messages.error(request, "You are not authorized to view this page.")
        return redirect('combined_login')  # or any login page

    pending_teachers = Teacher.objects.filter(is_verified=False)
    pending_students = Student.objects.filter(is_verified=False)

    if request.method == "POST":
        # ---------------- Teacher Approval ----------------
        teacher_id = request.POST.get("teacher_id_db")
        teacher_number = request.POST.get("teacher_number")

        if teacher_id and teacher_number:
            try:
                teacher = Teacher.objects.get(id=teacher_id)
                full_teacher_id = f"{TEACHER_PREFIX}{teacher_number.zfill(3)}"

                if Teacher.objects.filter(teacher_id=full_teacher_id).exists():
                    messages.error(request, f"Teacher ID {full_teacher_id} already exists.")
                else:
                    teacher.teacher_id = full_teacher_id
                    teacher.is_verified = True
                    teacher.save()
                    messages.success(request, f"Teacher {teacher.name} approved with ID {full_teacher_id}.")

            except Teacher.DoesNotExist:
                messages.error(request, "Teacher not found.")

        # ---------------- Student Approval ----------------
        student_id = request.POST.get("student_id_db")
        student_number = request.POST.get("student_number")

        if student_id and student_number:
            try:
                student = Student.objects.get(id=student_id)
                full_student_id = f"{STUDENT_PREFIX}{student_number.zfill(3)}"

                if Student.objects.filter(student_id=full_student_id).exists():
                    messages.error(request, f"Student ID {full_student_id} already exists.")
                else:
                    student.student_id = full_student_id
                    student.is_verified = True
                    student.save()
                    messages.success(request, f"Student {student.first_name} approved with ID {full_student_id}.")

            except Student.DoesNotExist:
                messages.error(request, "Student not found.")

        return redirect("verification-pending")

    context = {
        "pending_teachers": pending_teachers,
        "pending_students": pending_students,
    }
    return render(request, "authentication/verification_pending.html", context)


# FIXED: Corrected imports for password reset functionality
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.urls import reverse
from django.core.mail import send_mail
import uuid
from django.contrib import messages
from student.models import Student
from .models import Teacher, PasswordResetToken

def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = None
        user_type = None

        try:
            user = Student.objects.get(email=email)
            user_type = 'student'
        except Student.DoesNotExist:
            try:
                user = Teacher.objects.get(email=email)
                user_type = 'teacher'
            except Teacher.DoesNotExist:
                messages.error(request, "Email not found.")
                return render(request, 'forgot_password.html')

        # Generate token
        token = str(uuid.uuid4())
        PasswordResetToken.objects.create(user_id=user.id, user_type=user_type, token=token)

        # ✅ Encode user ID and build reset URL
        uidb64 = urlsafe_base64_encode(force_bytes(user.id))
        reset_url = request.build_absolute_uri(
            reverse('reset_password', kwargs={'uidb64': uidb64, 'token': token})
        )

        # Send email
        send_mail(
            subject='Password Reset Request',
            message=f'Hi {user.get_full_name()},\n\nClick the link below to reset your password:\n{reset_url}\n\nIf you did not request this, ignore this email.',
            from_email=None,
            recipient_list=[email],
            fail_silently=False,
        )

        messages.success(request, "Reset link sent to your email.")
        return redirect('forgot_password')

    return render(request, 'authentication/forgot-password.html')


from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils.http import urlsafe_base64_decode
from student.models import Student
from .models import Teacher, PasswordResetToken
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.hashers import make_password

def reset_password(request, uidb64, token):
    try:
        user_id = urlsafe_base64_decode(uidb64).decode()  # decode uidb64 to user id
    except Exception:
        messages.error(request, "Invalid password reset link.")
        return redirect('forgot_password')

    try:
        reset_token = PasswordResetToken.objects.get(user_id=user_id, token=token)
    except PasswordResetToken.DoesNotExist:
        messages.error(request, "Invalid or expired token.")
        return redirect('forgot_password')

    if reset_token.is_used:
        messages.error(request, "This reset link has already been used.")
        return redirect('forgot_password')

    if timezone.now() > reset_token.created_at + timedelta(hours=1):
        messages.error(request, "Password reset link has expired.")
        reset_token.delete()
        return redirect('forgot_password')

    if request.method == 'POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not password or not confirm_password:
            messages.error(request, "Please fill out all fields.")
            return render(request, 'authentication/reset-password.html', {'uidb64': uidb64, 'token': token})

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'authentication/reset-password.html', {'uidb64': uidb64, 'token': token})

        if reset_token.user_type == 'student':
            user = Student.objects.get(id=user_id)
        else:
            user = Teacher.objects.get(id=user_id)

        user.password=make_password(password)
        user.save()

        reset_token.is_used = True
        reset_token.save()

        messages.success(request, "Password reset successful! You can now log in.")
        return redirect('combined_login')

    return render(request, 'authentication/reset-password.html', {'uidb64': uidb64, 'token': token})


def land_page(request):
    return render(request,'authentication/primepath.html')