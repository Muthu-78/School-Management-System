from django.shortcuts import render

# Create your views here.

def departments(request):
    return render (request,'departments/departments.html')

def edit_departements(request):
    return render (request,'departments/edit-department.html')

def add_departements(request):
    return render (request,'departments/add-department.html')