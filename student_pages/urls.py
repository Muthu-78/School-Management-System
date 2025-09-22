from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    

#-------------------------------------------------------------------#
#----------S T U D E N T -- O N L Y ---S E E----P A G E S ----------#
#-------------------------------------------------------------------#
    path('s-holiday/',sholiday_list, name='S-holiday_list'),
    path('s-fees/', sfees_list, name='S-fees'),
    path('s-exam/', sexam_list, name='S-exam-list'),
    path('s-events', sevent_list, name='S-event-list'),
    path('s-time-table/',stime_table,name='S-time-table'),
    path('s-library/',slibrary,name='S-library'),
    path('s-sports/',ssports,name='S-sports'),
    path('s-hostel/',shostel,name='S-hostel'),
    path('s-transport/',stransport,name='S-transport'),

    path('my-profile/<str:student_id>/',student_profile,name="my-profile"),



    path('s-subjects/',ssubjects,name='S-subjects'),
    path('s-teachers/',steachers_list,name='S-teachers'),

    path('logout/student/', student_logout, name='student_logout'),



]


