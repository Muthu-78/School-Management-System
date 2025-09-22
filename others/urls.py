from django.contrib import admin
from django.urls import path
from .views import *

urlpatterns = [
    path('sports/',sports,name='sports'),
     path('edit_sport/<str:id_code>/',edit_sport, name='edit_sport'),
    path('delete_sport/<str:id_code>/',delete_sport,name='delete_sport'),
    path('add-sports/',add_sport,name='add-sports'),
    path('hostel/',hostel,name='hostel'),
    path('edit-rooms/<int:id>/',edit_rooms,name='edit-room'),
    path('delete-room/<int:id>/', delete_room, name='delete_room'),
    path('add-rooms/',add_rooms,name='add-room'),
    path('transport/',transport,name='transport'),
    path('edit-transport/<int:id>/',edit_transport,name='edit-transport'),
    path('delete-transport/<int:id>/', delete_transport, name='delete_transport'),
    path('add-transport/',add_transport,name='add-transport'),
    # path('blank-page/',blank_page,name='blank-page'),

    #---S T U D E N T --O N L Y -- P A G E S----#
    # path('s-sports/',ssports,name='S-sports'),
    # path('s-hostel/',shostel,name='S-hostel'),
    # path('s-transport/',stransport,name='S-transport'),

]


