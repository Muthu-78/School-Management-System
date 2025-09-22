from django.shortcuts import render, redirect, get_object_or_404
from .models import Subject  
from django.contrib.auth.decorators import login_required
from home_auth.decorators import *



# def ssubjects(request):
#     all_subjects = Subject.objects.all()
#     return render(request, 'student-only/ssubjects.html', {'subjects': all_subjects})






# @login_required
def subjects(request):
    all_subjects = Subject.objects.all()
    return render(request, 'subjects/subjects.html', {'subjects': all_subjects})


# @login_required
# @teacher_required
def add_subject(request):
    subject_choices = Subject.SUBJECT_CHOICES
    class_choices = Subject.CLASS_CHOICES

    if request.method == "POST":
        id = request.POST['id']
        name = request.POST['name']
        class_number = request.POST['class_number']
        Subject.objects.create(id=id, name=name, class_number=class_number)
        return redirect('subjects')

    return render(request, 'subjects/add-subject.html', {
        'subject_choices': subject_choices,
        'class_choices': class_choices,
    })


# @login_required
# @teacher_required
def edit_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    subject_choices = Subject.SUBJECT_CHOICES
    class_choices = Subject.CLASS_CHOICES

    if request.method == 'POST':
        subject.name = request.POST.get('name')
        subject.class_number = request.POST.get('class_number')
        subject.save()
        return redirect('subjects')

    return render(request, 'subjects/edit-subject.html', 
                  {'subject': subject,
                  'subject_choices':subject_choices,
                  'class_choices':class_choices})


# @login_required
# @teacher_required
def delete_subject(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    subject.delete()
    return redirect('subjects')