from django.contrib import admin
from django.urls import path,include
from .views import *

urlpatterns = [
    path('subjects/',subjects,name='subjects'),
    path('edit-subject/<str:subject_id>/', edit_subject, name='edit-subject'),
    path('add-subject/',add_subject,name='add-subject'),
    path('delete-subject/<str:subject_id>/', delete_subject, name='delete-subject'),  

]


