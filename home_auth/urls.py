# teacherapp/urls.py
from django.urls import path
from .views import *

urlpatterns = [
    path('',land_page,name='land_page'),
    path('login', combined_login, name='combined_login'),
    path('register/', combined_registration, name='combined_registration'),
   

    path('logout/teacher/', teacher_logout, name='teacher_logout'),

    path('teacher/dashboard/', teacher_dashboard, name='teacher_dashboard'),
    path('student-dashboard/',student_dashboard,name='student_dashboard'),
     path('verification-pending/',verification_pending,name='verification-pending'),


    path('forgot-password/', forgot_password, name='forgot_password'),
    path('reset-password/<uidb64>/<token>/', reset_password, name='reset_password'),

]











































































































































# # home_auth/urls.py
# from django.contrib import admin
# from django.urls import path
# from . import views
# from school.views import *

# urlpatterns = [
#     path('signup/', views.signup_view, name='signup'),
#     path('', views.login_view, name='login'),
#     path('forgot-password/', views.forgot_password_view, name='forgot-password'),
#     path('reset-password/<str:token>/', views.reset_password_view, name='reset-password'),
#     path('logout/', views.logout_view, name='logout'),
   
# ]