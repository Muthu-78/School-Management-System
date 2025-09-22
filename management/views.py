from django.shortcuts import render,redirect
from .models import *
from django.http import HttpResponseForbidden
from django.shortcuts import render, get_object_or_404, redirect
from .models import Event
from .forms import EventForm
from django.utils import timezone
from django.contrib import messages
# from home_auth.decorators import *
from django.contrib.auth.decorators import login_required



#-------------------------------------------------------------------#
#----------S T U D E N T -- O N L Y ---S E E----P A G E S ----------#
#-------------------------------------------------------------------#

# def sholiday_list(request):
#     holidays = Holiday.objects.all().order_by('start_date')
#     return render(request, 'student-only/sholiday.html', {'holidays': holidays})



# def sfees_list(request):
#     fees = Fees.objects.all()
#     context = {
#         'fees': fees
#     }
#     return render(request, 'student-only/sfees.html', context)



# def sexam_list(request):
#     exams = Exam.objects.all().order_by('-event_date')
#     can_edit = is_teacher(request.user)
#     return render(request, 'student-only/sexam.html', {'exams': exams})




# def sevent_list(request):
#     events = Event.objects.all().order_by('start_datetime')
#     total_events = events.count()
#     upcoming_events = events.filter(start_datetime__gte=timezone.now()).count()
#     completed_events = events.filter(end_datetime__lt=timezone.now()).count()
    
#     context = {
#         'events': events,
#         'total_events': total_events,
#         'upcoming_events': upcoming_events,
#         'completed_events': completed_events,
#     }
#     return render(request, 'student-only/sevent.html', context)


# def stime_table(request):
#     timetables = TimeTable.objects.all()
#     context = {
#         'timetables': timetables
#     }
#     return render(request, 'student-only/stime-table.html', context)


# def slibrary(request):
#     books = Book.objects.all()
#     context = {
#         'books': books
#     }
#     return render(request, 'student-only/slibrary.html', context)




#-------------------------------------------------------------------#
#--T E A C H E R --&-- A D M I N -- O N L Y ---S E E----P A G E S --#
#-------------------------------------------------------------------#




# Create your views here.
# @login_required
def fee_collection_list(request):
    fees = FeeCollection.objects.all()
    return render(request, 'management/fees-collections.html', {'fees': fees})

# Add Fee Collection
# @login_required
# @admin_or_teacher_required
def add_fee_collection(request):
    if request.method == 'POST':
        student_id = request.POST.get('student_id').strip()
        student_name = request.POST.get('student_name').strip()
        gender = request.POST.get('gender')
        student_class = request.POST.get('student_class')
        fee_type = request.POST.get('fee_type')
        amount = request.POST.get('amount')
        paid_date = request.POST.get('paid_date')

        if not all([student_id, student_name, gender, student_class, fee_type, amount, paid_date]):
            messages.error(request, "All fields are required!")
        else:
            FeeCollection.objects.create(
                student_id=student_id,
                student_name=student_name,
                gender=gender,
                student_class=student_class,
                fee_type=fee_type,
                amount=amount,
                paid_date=paid_date
            )
            return redirect('fee_collection_list')
    classes = ['LKG','UKG','1','2','3','4','5','6','7','8','9','10','11','12']
    fee_types = ['Mess Fees','Exam Fees','Class Test','Transport Fees','Other']
    context = {
        'classes': classes,
        'fee_types': fee_types,
    }
    return render(request, 'management/add-fees-collection.html', context)

# Edit Fee Collection
# @login_required
# @admin_or_teacher_required
def edit_fee_collection(request, fee_id):
    fee = get_object_or_404(FeeCollection, id=fee_id)

    if request.method == 'POST':
        student_id = request.POST.get('student_id').strip()
        student_name = request.POST.get('student_name').strip()
        gender = request.POST.get('gender')
        student_class = request.POST.get('student_class')
        fee_type = request.POST.get('fee_type')
        amount = request.POST.get('amount')
        paid_date = request.POST.get('paid_date')

        if not all([student_id, student_name, gender, student_class, fee_type, amount, paid_date]):
            messages.error(request, "All fields are required!")
        else:
            fee.student_id = student_id
            fee.student_name = student_name
            fee.gender = gender
            fee.student_class = student_class
            fee.fee_type = fee_type
            fee.amount = amount
            fee.paid_date = paid_date
            fee.save()
            return redirect('fee_collection_list')
    classes = ['LKG','UKG','1','2','3','4','5','6','7','8','9','10','11','12']
    fee_types = ['Mess Fees','Exam Fees','Class Test','Transport Fees','Other']
    context = {
        'classes': classes,
        'fee_types': fee_types,
        'fee':fee
    }
    return render(request, 'management/edit-fee-collection.html', context)


# Delete Fee Collection
# @login_required
# @admin_or_teacher_required
def delete_fee_collection(request, fee_id):
    fee = get_object_or_404(FeeCollection, id=fee_id)
    fee.delete()
    return redirect('fee_collection_list')



#----------------------------------------------------------------#
#----------------------------------------------------------------#

from .forms import ExpenseForm

# @login_required
def expenses_list(request):
    expenses = Expense.objects.all().order_by('-purchase_date')
    return render(request, 'management/expenses.html', {'expenses': expenses})
from .models import Expense, TeacherDetail

# @login_required
# @teacher_required
def add_expenses(request):
    if request.method == 'POST':
        # Handle form submission here
        Expense.objects.create(
            item_name=request.POST.get('item_name'),
            item_quantity=request.POST.get('item_quantity'),
            amount=request.POST.get('amount'),
            purchase_source=request.POST.get('purchase_source'),
            purchase_date=request.POST.get('purchase_date'),
            purchased_by=TeacherDetail.objects.get(id=request.POST.get('purchased_by')) if request.POST.get('purchased_by') else None,
            payment_mode=request.POST.get('payment_mode'),
            bill_number=request.POST.get('bill_number'),
            category=request.POST.get('category'),
            approved_by=request.POST.get('approved_by'),
            remarks=request.POST.get('remarks'),
            attachments=request.FILES.get('attachments'),
        )
        return redirect('expenses_list')
    
    context = {
        'teachers': TeacherDetail.objects.all(),
        'payment_modes': Expense._meta.get_field('payment_mode').choices,
        'categories': Expense._meta.get_field('category').choices,
        'approved_by_options': Expense._meta.get_field('approved_by').choices,
    }
    return render(request, 'management/add-expenses.html', context)

#-------------------------------------------------------------------#
# #-------------------------------------------------------------------#
# @login_required
# @admin_or_teacher_required
def salary_list(request):
    teachers = TeacherDetail.objects.prefetch_related('subjects').all()
    return render(request, 'management/salary.html', {'teachers': teachers})

# @login_required
# @admin_required
def add_salary(request):
    teachers = TeacherDetail.objects.all()

    if request.method == 'POST':
        teacher_id = request.POST.get('teacher')
        amount = request.POST.get('amount')
        status = request.POST.get('status')
        joining_date = request.POST.get('joining_date')

        if teacher_id and amount and status and joining_date:
            teacher = get_object_or_404(TeacherDetail, id=teacher_id)
            salary, created = Salary.objects.get_or_create(teacher=teacher)
            salary.amount = amount
            salary.status = status
            salary.joining_date = joining_date
            salary.save()

            messages.success(request, 'Salary added/updated successfully.')
            return redirect(reverse('salary'))
        else:
            messages.error(request, 'Please fill all fields.')

    return render(request, 'management/add-salary.html', {
        'teachers': teachers,
    })


from django.urls import reverse

from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages
from .models import TeacherDetail, Salary

# @login_required
# @admin_required
def edit_salary(request, teacher_id):
    teacher = get_object_or_404(TeacherDetail, id=teacher_id)
    salary, created = Salary.objects.get_or_create(teacher=teacher)

    if request.method == 'POST':
        amount = request.POST.get('amount')
        status = request.POST.get('status')
        joining_date = request.POST.get('joining_date')

        if amount and status and joining_date:
            salary.amount = amount
            salary.status = status
            salary.joining_date = joining_date
            salary.save()

            messages.success(request, 'Salary updated successfully.')
            return redirect(reverse('salary'))
        else:
            messages.error(request, 'Please fill all fields.')

    return render(request, 'management/edit_salary.html', {
        'teacher': teacher,
        'salary': salary,
    })


#------------------------------------------------------------#
#------------------------------------------------------------#


# @login_required
def holiday_list(request):
    holidays = Holiday.objects.all().order_by('start_date')
    return render(request, 'management/holiday.html', {'holidays': holidays})

# Add holiday
# @login_required
# @admin_or_teacher_required
def add_holiday(request):
    if request.method == "POST":
        holiday_id = request.POST.get('holiday_id').strip()
        name = request.POST.get('name').strip()
        holiday_type = request.POST.get('holiday_type')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')

        # Manual validation
        if not holiday_id or not name or not holiday_type or not start_date or not end_date:
            messages.error(request, "All fields are required.")
        elif Holiday.objects.filter(holiday_id=holiday_id).exists():
            messages.error(request, "Holiday ID must be unique.")
        else:
            Holiday.objects.create(
                holiday_id=holiday_id,
                name=name,
                holiday_type=holiday_type,
                start_date=start_date,
                end_date=end_date
            )
            messages.success(request, "Holiday added successfully!")
            return redirect('holiday_list')

    return render(request, 'management/add-holiday.html')

# @login_required
# @admin_or_teacher_required
def edit_holiday(request, holiday_id):
    holiday = get_object_or_404(Holiday, id=holiday_id)


    if request.method == "POST":
        holiday.holiday_id = request.POST.get('holiday_id').strip()
        holiday.name = request.POST.get('name').strip()
        holiday.holiday_type = request.POST.get('holiday_type')
        holiday.start_date = request.POST.get('start_date')
        holiday.end_date = request.POST.get('end_date')

    
        if not holiday.holiday_id or not holiday.name or not holiday.holiday_type or not holiday.start_date or not holiday.end_date:
            messages.error(request, "All fields are required.")
        else:
            holiday.save()
            messages.success(request, "Holiday updated successfully!")
            return redirect('holiday_list')

    return render(request, 'management/edit-holiday.html', {'holiday': holiday})

# @login_required
# @admin_or_teacher_required
def delete_holiday(request, holiday_id):
    holiday = get_object_or_404(Holiday, id=holiday_id)
    holiday.delete()
    messages.success(request, "Holiday deleted successfully!")
    return redirect('holiday_list')

#---------------------------------------------------------------------#
#---------------------------------------------------------------------#

# @login_required
def fees_list(request):
    fees = Fees.objects.all()
    context = {
        'fees': fees
    }
    return render(request, 'management/fees.html', context)
# @login_required
# @teacher_required
def add_fees(request):
    if request.method == 'POST':
        fee_id = request.POST.get('fee_id')
        fee_type = request.POST.get('fee_type')
        class_name = request.POST.get('class_name')
        amount = request.POST.get('amount')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')

        # Manual validation
        if not fee_id or not fee_type or not class_name or not amount or not start_date or not end_date:
            messages.error(request, "All fields are required.")
        else:
            try:
                amount_value = float(amount)
                new_fee = Fees(
                    fee_id=fee_id,
                    fee_type=fee_type,
                    class_name=class_name,
                    amount=amount_value,
                    start_date=start_date,
                    end_date=end_date
                )
                new_fee.save()
                messages.success(request, "Fee added successfully!")
                return redirect('fees')
            except ValueError:
                messages.error(request, "Amount should be a valid number.")

    return render(request, 'management/add-fees.html')

# @login_required
# @teacher_required
def edit_fees(request, fee_id):
    fee = get_object_or_404(Fees, fee_id=fee_id)

    if request.method == 'POST':
        fee.fee_type = request.POST.get('fee_type')
        fee.class_name = request.POST.get('class_name')
        fee.amount = request.POST.get('amount')
        fee.start_date = request.POST.get('start_date')
        fee.end_date = request.POST.get('end_date')

        if not fee.fee_type or not fee.class_name or not fee.amount or not fee.start_date or not fee.end_date:
            messages.error(request, "All fields are required.")
        else:
            try:
                fee.amount = float(fee.amount)
                fee.save()
                messages.success(request, "Fee updated successfully!")
                return redirect('fees')  # Make sure this name matches your urls.py
            except ValueError:
                messages.error(request, "Amount should be a valid number.")

    # Updated context to pass fee types as a list
    fee_types = ["Class Test", "Exam Fees", "Hostel Fees", "Transport Fees", "Mess Fees"]

    context = {
        'fee': fee,
        'class_numbers': range(1, 13),
        'fee_types': fee_types,  # added
    }
    return render(request, 'management/edit-fees.html', context)

# @login_required
# @teacher_required
def delete_fees(request, fee_id):
    fee = get_object_or_404(Fees, fee_id=fee_id)
    fee.delete()
    messages.success(request, "Fee record deleted successfully.")
    return redirect('fees')  # redirect to the fees list page


#------------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------------------#
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .utils import is_student, is_teacher, is_admin
from .decorators import teacher_required
from .models import Exam

# @login_required
def exam_list(request):
    exams = Exam.objects.all().order_by('-event_date')
    can_edit = is_teacher(request.user)
    return render(request, 'management/exam.html', {'exams': exams})


# @login_required
# @teacher_required
def add_exam(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        class_name = request.POST.get('class_name')
        subject = request.POST.get('subject')
        fees = request.POST.get('fees')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')
        event_date = request.POST.get('event_date')

        Exam.objects.create(
            name=name,
            class_name=class_name,
            subject=subject,
            fees=fees,
            start_time=start_time,
            end_time=end_time,
            event_date=event_date
        )
        return redirect('exam-list')

    return render(request, 'management/add-exam.html')



# @login_required
# @teacher_required
def edit_exam(request, pk):
    exam = get_object_or_404(Exam, pk=pk)

    if request.method == 'POST':
        exam.name = request.POST.get('name')
        exam.class_name = request.POST.get('class_name')
        exam.subject = request.POST.get('subject')
        exam.fees = request.POST.get('fees')
        exam.start_time = request.POST.get('start_time')
        exam.end_time = request.POST.get('end_time')
        exam.event_date = request.POST.get('event_date')
        exam.save()
        return redirect('exam-list')

    return render(request, 'management/edit-exam.html', {'exam': exam})



# @login_required
# @teacher_required
def delete_exam(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    
    exam.delete()
    return redirect('exam-list')
    

#---------------------------------------------------------------------------------#
#---------------------------------------------------------------------------------#


# @login_required
def event_list(request):
    events = Event.objects.all().order_by('start_datetime')
    total_events = events.count()
    upcoming_events = events.filter(start_datetime__gte=timezone.now()).count()
    completed_events = events.filter(end_datetime__lt=timezone.now()).count()
    
    context = {
        'events': events,
        'total_events': total_events,
        'upcoming_events': upcoming_events,
        'completed_events': completed_events,
    }
    return render(request, 'management/event.html', context)

# @login_required
# @admin_or_teacher_required
def add_event(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('event-list')
    else:
        form = EventForm()
    return render(request, 'management/add-event.html', {'form': form})


# @login_required
# @admin_or_teacher_required
def edit_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('event-list')
    else:
        form = EventForm(instance=event)
    return render(request, 'management/edit-event.html', {'form': form})

# @login_required
# @admin_or_teacher_required
def delete_event(request, pk):
    event = get_object_or_404(Event, pk=pk)
    event.delete()
    return redirect('event-list')

#--------------------------------------------------------------------------------------------#
#_-------------------------------------------------------------------------------------------#

# @login_required
def time_table(request):
    timetables = TimeTable.objects.all()
    context = {
        'timetables': timetables
    }
    return render(request, 'management/time-table.html', context)

# @login_required
# @admin_or_teacher_required
def delete_time_table(request, timetable_id):
    timetable = get_object_or_404(TimeTable, id=timetable_id)
    timetable.delete()
    return redirect('time-table')

# @login_required
# @admin_or_teacher_required
def edit_time_table(request, timetable_id):
    timetable = get_object_or_404(TimeTable, id=timetable_id)

    if request.method == 'POST':
        # Retrieve updated values from the form
        timetable.teacher_id = request.POST.get('teacher_id')
        timetable.teacher_name = request.POST.get('teacher_name')
        timetable.class_name = request.POST.get('class_name')
        timetable.section = request.POST.get('section')
        timetable.subject = request.POST.get('subject')
        timetable.date = request.POST.get('date')
        timetable.start_time = request.POST.get('start_time')
        timetable.end_time = request.POST.get('end_time')
        
        timetable.save() 
        return redirect('time-table')  
   
    context = {
        'timetable': timetable
    }
    return render(request, 'management/edit-time-table.html', context)

# @login_required
# @admin_or_teacher_required
def add_time_table(request):
    if request.method == 'POST':
        teacher_id = request.POST.get('teacher_id')
        teacher_name = request.POST.get('teacher_name')
        class_name = request.POST.get('class_name')
        section = request.POST.get('section')
        subject = request.POST.get('subject')
        date = request.POST.get('date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')

        # Create a new timetable entry
        TimeTable.objects.create(
            teacher_id=teacher_id,
            teacher_name=teacher_name,
            class_name=class_name,
            section=section,
            subject=subject,
            date=date,
            start_time=start_time,
            end_time=end_time
        )
        return redirect('time-table')  # Redirect to timetable list view after saving

    return render(request, 'management/add-time-table.html')


#----------------------------------------------------------------------------------------#
# #----------------------------------------------------------------------------------------#
# @login_required
def library(request):
    books = Book.objects.all()
    context = {
        'books': books
    }
    return render(request, 'management/library.html', context)

# @login_required
# @admin_or_teacher_required
def delete_book(request, book_id):
    if request.method == 'POST':
        book = get_object_or_404(Book, book_id=book_id)
        book.delete()
        return redirect('library')
    else:
        return HttpResponseForbidden("You are not allowed to delete this way.")


from django.shortcuts import render, redirect, get_object_or_404
# @login_required
# @admin_or_teacher_required
def edit_books(request, book_id):
    book = get_object_or_404(Book, book_id=book_id)

    if request.method == 'POST':
        book.book_name = request.POST.get('book_name')
        book.language = request.POST.get('language')
        book.department = request.POST.get('department')
        book.class_name = request.POST.get('class')
        book.type = request.POST.get('type')
        book.status = request.POST.get('status')
        
        book.save()

        return redirect('library')

    context = {
        'book': book
    }
    return render(request, 'management/edit-books.html', context)


# @login_required
# @teacher_required
def add_books(request):
    if request.method == 'POST':
        book_id = request.POST.get('book_id')
        book_name = request.POST.get('book_name')
        language = request.POST.get('language')
        department = request.POST.get('department')
        clas = request.POST.get('class')
        type = request.POST.get('type')
        status = request.POST.get('status')

        Book.objects.create(
            book_id=book_id,
            book_name=book_name,
            language=language,
            department=department,
            class_name=clas,
            type=type,
            status=status,
        )
        return redirect('library')
    
    context = {
        'language_choices': Book.LANGUAGE_CHOICES,
        'class_choices': Book.CLASS_CHOICES,
        'type_choices': Book.TYPE_CHOICES,
        'status_choices': Book.STATUS_CHOICES,
    }
    return render(request, 'management/add-books.html', context)



#------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------------#
        

