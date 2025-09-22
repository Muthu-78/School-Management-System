from django.contrib import admin
from django.urls import path,include
from .views import *

urlpatterns = [
    path('',index,name='index'),
    path('inbox/',inbox,name='inbox'),
path('teacher/profile/<int:id>/', teacher_profile, name='teacher-profile'),  
  path('teacher-dashboard/',teacher_dashboard,name='t-dashboard'),
    
]


