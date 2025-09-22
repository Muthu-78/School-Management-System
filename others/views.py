from django.shortcuts import render,redirect,get_object_or_404,HttpResponse
from .models import *
from django.http import HttpResponseForbidden
from django.contrib import messages
from home_auth.decorators import *
from django.contrib.auth.decorators import login_required


#----------------------------------------------------------------------#
#-----S T U D E N T S ------ C A N ------S E E ------P A G E S---------#


# def ssports(request):
#     sports_list=Sportevent.objects.all()
#     context={
#         'sports_list':sports_list
#     }

#     return render(request,'student-only/ssports.html',context)

# def shostel(request):
#     rooms_list=Hostel.objects.all()
#     context={
#         'rooms_list':rooms_list
#     }
#     return render (request,'student-only/shostel.html',context)



# def stransport(request):
#     query = request.GET.get('q', '')  # get the search query from URL
#     if query:
#         transport_list = Transport.objects.filter(
#             Q(vehicle_id__icontains=query) |
#             Q(route_name__icontains=query) |
#             Q(vehicle_number__icontains=query) |
#             Q(driver_name__icontains=query) |
#             Q(driver_license__icontains=query) |
#             Q(contact_number__icontains=query) |
#             Q(driver_address__icontains=query)
#         )
#     else:
#         transport_list = Transport.objects.all()

#     context = {
#         'transport_list': transport_list,
#         'query': query
#     }
#     return render(request,'student-only/stransport.html',context)










# @login_required
def sports(request):
    sports_list=Sportevent.objects.all()
    context={
        'sports_list':sports_list
    }

    return render(request,'others/sports.html',context)


# @login_required
# @admin_or_teacher_required
def delete_sport(request,id_code):
    if request.method=="POST":
        sport=get_object_or_404(Sportevent,id_code=id_code)
        sport.delete()
        return redirect('sports')
    return HttpResponseForbidden()


# @login_required
# @admin_or_teacher_required
def edit_sport(request, id_code):
    sport = get_object_or_404(Sportevent, id_code=id_code)
    if request.method == "POST":
        sport.sport_name = request.POST.get("sport_name")
        sport.coach = request.POST.get("coach")
        sport.venue = request.POST.get("venue")
        sport.gender_category = request.POST.get("gender_category")
        sport.season = request.POST.get("season")
        sport.sponsor = request.POST.get("sponsor")
        sport.coach_email = request.POST.get("coach_email")
        sport.coach_contact = request.POST.get("coach_contact")
        sport.status = request.POST.get("status")
        sport.save()
        return redirect('sports')  # your list view
    return render(request, 'others/edit-sports.html', {'sport': sport})

# @login_required
# @admin_or_teacher_required
def add_sport(request):
    if request.method == "POST":
        # Get data from form
        id_code = request.POST.get('id_code')
        name = request.POST.get('name')
        coach = request.POST.get('coach')
        venue = request.POST.get('venue')
        gender_category = request.POST.get('gender_category')
        season = request.POST.get('season')
        sponsor = request.POST.get('sponsor')
        coach_email = request.POST.get('coach_email')
        coach_contact = request.POST.get('coach_contact')
        status = request.POST.get('status')

        # Check if a sport with the same id_code already exists
        if Sportevent.objects.filter(id_code=id_code).exists():
            messages.error(request, f"Sport ID '{id_code}' already exists! Please use a different ID.")
            return render(request, 'others/add-sports.html', {
                'id_code': id_code,
                'name': name,
                'coach': coach,
                'venue': venue,
                'gender_category': gender_category,
                'season': season,
                'sponsor': sponsor,
                'coach_email': coach_email,
                'coach_contact': coach_contact,
                'status': status
            })

        # Create new SportEvent object
        Sportevent.objects.create(
            id_code=id_code,
            sport_name=name,
            coach=coach,
            venue=venue,
            gender_category=gender_category,
            season=season,
            sponsor=sponsor,
            coach_email=coach_email,
            coach_contact=coach_contact,
            status=status
        )

        # Show success message and redirect
        messages.success(request, f"Sport '{name}' added successfully!")
        return redirect('sports')  # Redirect to the sports listing page

    # GET request
    return render(request, 'others/add-sports.html')



# @login_required

def hostel(request):
    rooms_list=Hostel.objects.all()
    context={
        'rooms_list':rooms_list
    }
    return render (request,'others/hostel.html',context)

# @login_required
# @admin_or_teacher_required
def edit_rooms(request, id):
    rooms = get_object_or_404(Hostel, id=id)

    if request.method == "POST":
        rooms.block = request.POST.get('block')
        rooms.room_number = request.POST.get('room_number')
        rooms.room_type = request.POST.get('room_type')
        rooms.no_of_beds = request.POST.get('no_of_beds')
        rooms.cost_per_bed = request.POST.get('cost_per_bed')
        rooms.availability = request.POST.get('availability')
        rooms.save()
        return redirect('hostel')   # redirect back to hostel list page

    context = {
        'room': rooms
    }
    return render(request, 'others/edit-room.html', context)


# @login_required
# @admin_or_teacher_required
def delete_room(request,id):
    if request.method=="POST":
        room=get_object_or_404(Hostel,id=id)
        room.delete()
        return redirect('hostel')
    return HttpResponseForbidden()

# @login_required
# @admin_or_teacher_required
def add_rooms(request):
    if request.method=="POST":
        block = request.POST.get('block')
        room_number = request.POST.get('room_number')
        room_type = request.POST.get('room_type')
        no_of_beds = request.POST.get('Number_of_beds')
        cost_per_bed= request.POST.get('cost_per_bed')
        availability = request.POST.get('Availability')
       
        # --- Save it in the Hostel  ---
        Rooms =Hostel.objects.create(
            block=block,
            room_number=room_number,
            room_type=room_type,
            no_of_beds=no_of_beds,
            cost_per_bed=cost_per_bed,
            availability=availability
        )

        return redirect("hostel")

    return render(request,'others/add-room.html')


from django.db.models import Q
# @login_required

def transport(request):
    query = request.GET.get('q', '')  # get the search query from URL
    if query:
        transport_list = Transport.objects.filter(
            Q(vehicle_id__icontains=query) |
            Q(route_name__icontains=query) |
            Q(vehicle_number__icontains=query) |
            Q(driver_name__icontains=query) |
            Q(driver_license__icontains=query) |
            Q(contact_number__icontains=query) |
            Q(driver_address__icontains=query)
        )
    else:
        transport_list = Transport.objects.all()

    context = {
        'transport_list': transport_list,
        'query': query
    }
    return render(request,'others/transport.html',context)


# @login_required
# @admin_or_teacher_required
def edit_transport(request,id):
    transport = get_object_or_404(Transport, id=id)

    if request.method == "POST":
        # handle saving the updated form here
        transport.route_name = request.POST.get('route-name')
        transport.vehicle_number = request.POST.get('vehicle-number')
        transport.vehicle_id = request.POST.get('vehicle-id')
        transport.driver_name = request.POST.get('driver-name')
        transport.driver_license = request.POST.get('driver-license')
        transport.contact_number = request.POST.get('contact-number')
        transport.driver_address = request.POST.get('driver-address')
        transport.save()
        return redirect('transport')

    context = {
        'transport': transport
    }
    return render(request, 'others/edit-transport.html', context)

# @login_required
# @admin_or_teacher_required
def add_transport(request):
    if request.method=="POST":
        vehicle_ID = request.POST.get('vehicle-ID')
        route_name = request.POST.get('route-name')
        vehicle_number = request.POST.get('vehicle-number')
        driver_name = request.POST.get('driver-name')
        driver_license= request.POST.get('driver-license')
        contact_number = request.POST.get('contact-number')
        driver_address = request.POST.get('driver-address')

       
        # --- Save it in the Transport  ---
        transport = Transport.objects.create(
            vehicle_id=vehicle_ID,
            route_name=route_name,
            vehicle_number=vehicle_number,
            driver_name=driver_name,
            driver_license=driver_license,
            contact_number=contact_number,
            driver_address=driver_address,
           
        )
        return redirect("transport")
    return render(request,'others/add-transport.html')

# def blank_page(request):
#     return render (request,'others/blank-page.html')
from django.contrib.auth.decorators import login_required


# @login_required
# @admin_or_teacher_required
def delete_transport(request,id):
    if request.method=="POST":
        transport=get_object_or_404(Transport,id=id)
        transport.delete()
        return redirect('transport')
    return HttpResponseForbidden()