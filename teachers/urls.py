from django.contrib import admin
from django.urls import path,include
from .views import *



urlpatterns = [
    
    path('teachers/',teachers_list,name='teachers'),
    path('add-teacher/', add_teacher, name='add-teacher'), 
     path('teachers/teachers-detail/<str:teacher_id>/', view_teacher, name="view_teacher"),
     path('edit-teacher/<int:id>/', edit_teacher, name='edit-teacher'),
    path('<int:teacher_id>/delete/', delete_teacher, name='delete-teacher'),
    path('teachers/add/', add_teacheri, name='Add-teacher-details'),
    # path('teacher-dashboard/',teacher_dashboard,name='teacher_dashboard'),

    #  path('teachers/',steachers_list,name='S-teachers'),
   
]