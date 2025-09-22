from django.shortcuts import render
from django.db.models import Q
from django.shortcuts import render,redirect
from management.models import *
from django.http import HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect
from management.models import *
from others.models import *
from student.models import *
from subjects.models import *
from management.forms import EventForm
from django.utils import timezone
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator


#-------------------------------------------------------------------#
#----------S T U D E N T -- O N L Y ---S E E----P A G E S ----------#
#-------------------------------------------------------------------#

def sholiday_list(request):
    query = request.GET.get('q', '')
    if query:
        holidays = Holiday.objects.filter(
            Q(name__icontains=query) |
            Q(holiday_type__icontains=query) |
            Q(holiday_id__icontains=query)
        ).order_by('start_date')
    else:
        holidays = Holiday.objects.all().order_by('start_date')
    
    context = {
        'holidays': holidays,
        'query': query
    }
    return render(request, 'student-pages/sholiday.html', context)


def sfees_list(request):
    query = request.GET.get('q', '')
    if query:
        fees = Fees.objects.filter(
            Q(fee_id__icontains=query) |
            Q(fee_type__icontains=query) |
            Q(class_name__icontains=query)
        )
    else:
        fees = Fees.objects.all()
    
    context = {
        'fees': fees,
        'query': query
    }
    return render(request, 'student-pages/sfees.html', context)


def sexam_list(request):
    query = request.GET.get('q', '')
    if query:
        exams = Exam.objects.filter(
            Q(name__icontains=query) |
            Q(class_name__icontains=query) |
            Q(subject__icontains=query)
        ).order_by('-event_date')
    else:
        exams = Exam.objects.all().order_by('-event_date')
    
    context = {
        'exams': exams,
        'query': query
    }
    return render(request, 'student-pages/sexam.html', context)


def sevent_list(request):
    query = request.GET.get('q', '')
    
    if query:
        events = Event.objects.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(location__icontains=query) |
            Q(status__icontains=query)
        ).order_by('start_datetime')
    else:
        events = Event.objects.all().order_by('start_datetime')
    
    total_events = events.count()
    upcoming_events = events.filter(start_datetime__gte=timezone.now()).count()
    completed_events = events.filter(end_datetime__lt=timezone.now()).count()
    
    context = {
        'events': events,
        'total_events': total_events,
        'upcoming_events': upcoming_events,
        'completed_events': completed_events,
        'query': query,
    }
    return render(request, 'student-pages/sevent.html', context)


def stime_table(request):
    query = request.GET.get('q', '')
    if query:
        timetables = TimeTable.objects.filter(
            Q(teacher_name__icontains=query) |
            Q(class_name__icontains=query) |
            Q(section__icontains=query) |
            Q(subject__icontains=query) |
            Q(teacher_id__icontains=query)
        )
    else:
        timetables = TimeTable.objects.all()
    
    context = {
        'timetables': timetables,
        'query': query
    }
    return render(request, 'student-pages/stime-table.html', context)


def slibrary(request):
    query = request.GET.get('q', '')
    if query:
        books = Book.objects.filter(
            Q(book_name__icontains=query) |
            Q(book_id__icontains=query) |
            Q(department__icontains=query) |
            Q(class_name__icontains=query) |
            Q(type__icontains=query) |
            Q(language__icontains=query) |
            Q(status__icontains=query)
        )
    else:
        books = Book.objects.all()
    
    context = {
        'books': books,
        'query': query
    }
    return render(request, 'student-pages/slibrary.html', context)


def ssports(request):
    query = request.GET.get('q', '')
    if query:
        sports_list = Sportevent.objects.filter(
            Q(sport_name__icontains=query) |
            Q(coach__icontains=query) |
            Q(venue__icontains=query) |
            Q(gender_category__icontains=query) |
            Q(season__icontains=query) |
            Q(sponsor__icontains=query) |
            Q(id_code__icontains=query)
        )
    else:
        sports_list = Sportevent.objects.all()
    
    context = {
        'sports_list': sports_list,
        'query': query
    }
    return render(request,'student-pages/ssports.html', context)


def shostel(request):
    query = request.GET.get('q', '')
    if query:
        rooms_list = Hostel.objects.filter(
            Q(block__icontains=query) |
            Q(room_number__icontains=query) |
            Q(room_type__icontains=query) |
            Q(availability__icontains=query) |
            Q(cost_per_bed__icontains=query)
        )
    else:
        rooms_list = Hostel.objects.all()
    
    context = {
        'rooms_list': rooms_list,
        'query': query
    }
    return render(request,'student-pages/shostel.html', context)


def stransport(request):
    query = request.GET.get('q', '')  # get the search query from URL
    if query:
        transport_list = Transport.objects.filter(
            Q(vehicle_id__icontains=query) |
            Q(route_name__icontains=query) |
            Q(vehicle_number__icontains=query) |
            Q(driver_name__icontains=query) |
            Q(driver_license__icontains=query) |
            Q(contact_number__icontains=query) |
            Q(driver_address__icontains=query)
        )
    else:
        transport_list = Transport.objects.all()

    context = {
        'transport_list': transport_list,
        'query': query
    }
    return render(request,'student-pages/stransport.html', context)



def ssubjects(request):
    query = request.GET.get('q', '')
    if query:
        all_subjects = Subject.objects.filter(
            Q(subject_name__icontains=query) |
            Q(subject_code__icontains=query) |
            Q(class_name__icontains=query)
        )
    else:
        all_subjects = Subject.objects.all()
    
    context = {
        'subjects': all_subjects,
        'query': query
    }
    return render(request, 'student-pages/ssubjects.html', context)


def steachers_list(request):
    query = request.GET.get('q', '')
    if query:
        teachers = TeacherDetail.objects.filter(
            Q(teacher__name__icontains=query) |
            Q(teacher__teacher_id__icontains=query) |
            Q(class_assigned__icontains=query) |
            Q(section__icontains=query) |
            Q(qualification__icontains=query) |
            Q(subjects__subject_name__icontains=query) |
            Q(teacher__mobile_number__icontains=query) |
            Q(teacher__email__icontains=query)
        ).distinct()  # distinct() to avoid duplicates from ManyToMany field
    else:
        teachers = TeacherDetail.objects.all()
    
    context = {
        'teachers': teachers,
        'query': query
    }
    return render(request, 'student-pages/steachers.html', context)


# -------- Student Logout --------
def student_logout(request):
    if 'student_id' in request.session:
        del request.session['student_id']
        messages.success(request, "You have been logged out successfully (Student).")
    else:
        messages.info(request, "You were not logged in as Student.")
    return redirect('combined_login')



def student_profile(request,student_id):
    student=get_object_or_404(Student,student_id=student_id)
    context={
        'student':student
    }
    return render (request,"student-pages/sstudents-details.html",context)
