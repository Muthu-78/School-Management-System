from django.db import models
from management.models import Book  # ✅ import only what you need


class Transport(models.Model):
    vehicle_id = models.CharField(max_length=10)
    route_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=50)
    driver_name = models.CharField(max_length=50)
    driver_license = models.CharField(max_length=100)
    contact_number = models.CharField(max_length=20)
    driver_address = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.route_name} - {self.vehicle_number}"


class Hostel(models.Model):
    block = models.CharField(max_length=10)
    room_number = models.IntegerField()

    NORMAL = 'Normal'
    AC = 'AC'
    SUITE = 'Suite'
    ROOM_TYPE_CHOICES = [
        (NORMAL, 'Normal'),
        (AC, 'AC'),
        (SUITE, 'Suite'),
    ]

    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES, default=NORMAL)
    no_of_beds = models.IntegerField()
    cost_per_bed = models.CharField(max_length=10)

    AVAILABLE = 'Available'
    NOT_AVAILABLE = 'Occupied'
    AVAILABILITY_CHOICES = [
        (AVAILABLE, 'Available'),
        (NOT_AVAILABLE, 'Occupied'),
    ]
    availability = models.CharField(max_length=20, choices=AVAILABILITY_CHOICES, default=AVAILABLE)

    def __str__(self):
        return f"{self.block} - {self.room_number} - {self.cost_per_bed}"


class Sportevent(models.Model):
    id_code = models.CharField(max_length=20, unique=True, verbose_name="ID", blank=False, null=False)
    sport_name = models.CharField(max_length=100, verbose_name="Sport Name")
    coach = models.CharField(max_length=100, verbose_name="Coach")
    venue = models.CharField(max_length=100, verbose_name="Venue")
    gender_category = models.CharField(max_length=50, verbose_name="Gender Category")
    season = models.CharField(max_length=50, verbose_name="Season")
    sponsor = models.CharField(max_length=100, verbose_name="Sponsor")
    coach_email = models.EmailField(verbose_name="Coach Email")
    coach_contact = models.CharField(max_length=15, verbose_name="Coach Contact")
    status = models.CharField(max_length=20, choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active')

    def __str__(self):
        return f"{self.sport_name} ({self.id_code})"


class BookIssue(models.Model):
    # ✅ use string reference to avoid circular import
    student = models.ForeignKey("student.Student", on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    issue_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=[('issued', 'Issued'), ('returned', 'Returned')])

    def __str__(self):
        return f"Issue: {self.student} -> {self.book} ({self.status})"
