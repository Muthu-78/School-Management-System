from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('fee-collection/', fee_collection_list, name='fee_collection_list'),
    path('add-fee-collection/',add_fee_collection, name='add_fee_collection'),
    path('edit-fee-collection/<int:fee_id>/',edit_fee_collection, name='edit_fee_collection'),
    path('delete-fee-collection/<int:fee_id>/',delete_fee_collection, name='delete_fee_collection'),

    path('expenses/',expenses_list, name='expenses_list'),
    path('add-expenses/',add_expenses, name='add-expenses'),

     path('salary/', salary_list, name='salary'),
    path('salary/edit/<int:teacher_id>/', edit_salary, name='edit-salary'),
    path('salary/add/', add_salary, name='add-salary'),


    path('holiday/', holiday_list, name='holiday_list'),
    path('holiday/add/', add_holiday, name='add_holiday'),
    path('edit-holiday/<str:holiday_id>/', edit_holiday, name='edit_holiday'),
    path('delete-holiday/<str:holiday_id>/', delete_holiday, name='delete-holiday'),

    path('fees/', fees_list, name='fees'),
    path('fees/add/', add_fees, name='add-fees'),
    path('fees/edit/<str:fee_id>/',edit_fees, name='edit-fees'),
    path('fees/delete/<str:fee_id>/', delete_fees, name='delete-fees'),

    path('exam/', exam_list, name='exam-list'),
    path('exam/add/', add_exam, name='add-exam'),
    path('exam/edit/<int:pk>/',edit_exam, name='edit-exam'),
    path('exam/delete/<int:pk>/',delete_exam, name='delete-exam'),
    
    path('events', event_list, name='event-list'),
    path('event/add/', add_event, name='add-event'),
    path('event/edit/<int:pk>/',edit_event, name='edit-event'),
    path('delete-event/<int:pk>/', delete_event, name='delete_event'),
   
    path('time-table/',time_table,name='time-table'),
    path('edit-time-table/<int:timetable_id>/', edit_time_table, name='edit-time-table'),
    path('add-time-table/',add_time_table,name='add-time-table'),
    path('delete-time-table/<int:timetable_id>/',delete_time_table, name='delete-time-table'),
   
   
    path('library/',library,name='library'),
    path('edit-book/<str:book_id>/',edit_books, name='edit_books'),
    path('add-books/',add_books,name='add-books'),
    path('delete-book/<str:book_id>/',delete_book, name='delete_book'),




#-------------------------------------------------------------------#
#----------S T U D E N T -- O N L Y ---S E E----P A G E S ----------#
#-------------------------------------------------------------------#

]


