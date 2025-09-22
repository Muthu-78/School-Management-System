
from django.contrib import admin
from .models import *

admin.site.register(Transport)




class HostelAdmin(admin.ModelAdmin):
    list_display = ('block', 'room_number', 'room_type', 'no_of_beds', 'cost_per_bed', 'availability')
    search_fields = ('block', 'room_number', 'room_type')
    list_filter = ('availability', 'room_type')
    ordering = ('block', 'room_number')

admin.site.register(Hostel, HostelAdmin)





@admin.register(Sportevent)
class Sportevent(admin.ModelAdmin):
    list_display = ('id_code', 'sport_name', 'coach', 'venue', 'gender_category', 'season', 'sponsor', 'coach_email', 'coach_contact', 'status')
    search_fields = ('sport_name', 'coach', 'venue', 'season', 'sponsor')
    list_filter = ('status', 'season', 'gender_category')