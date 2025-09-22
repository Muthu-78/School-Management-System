from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('departments/',departments,name='departments'),
    path('edit-department/',edit_departements,name='edit-department'),
    path('add-department/',add_departements,name='add-department'),
]


