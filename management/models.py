from django.db import models

from teachers.models import TeacherDetail

# Create your models here.

from django.db import models


class Book(models.Model):
    book_id = models.CharField(max_length=50, unique=True)

    book_name = models.CharField(max_length=255)

    LANGUAGE_CHOICES = [
        ('EN', 'English'),
        ('TA', 'Tamil'),
        ('HI', 'Hindi'),
    ]
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES)


    department = models.CharField(max_length=100)


    CLASS_CHOICES = [
        ('LKG', 'Class LKG'),
        ('UKG', 'Class UKG'),
        ('3', 'Class 3'),
        ('1', 'Class 1'),
        ('2', 'Class 2'),
        ('3', 'Class 3'),
        ('4', 'Class 4'),
        ('5', 'Class 5'),
        ('6', 'Class 6'),
        ('7', 'Class 7'),
        ('8', 'Class 8'),
        ('9', 'Class 9'),
        ('10', 'Class 10'),
        ('11', 'Class 11'),
        ('12', 'Class 12'),
      
    ]
    class_name = models.CharField(max_length=10, choices=CLASS_CHOICES)

    TYPE_CHOICES = [
        ('textbook', 'Textbook'),
        ('DVD', 'DVD'),
        ('magazine', 'Magazine'),
        ('references','References'),

    ]
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)


    STATUS_CHOICES = [
        ('In stock', 'In stock'),
        ('out of stock', 'out of stock'),
        ('damaged', 'Damaged'),
        ('lost', 'Lost'),
       
    ]
    status = models.CharField(max_length=50, choices=STATUS_CHOICES)

    def __str__(self):
        return f"{self.book_name} ({self.book_id})"







class TimeTable(models.Model):
    teacher_id = models.CharField(max_length=50)
    teacher_name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=50)
    section = models.CharField(max_length=50)
    subject = models.CharField(max_length=100)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.class_name} {self.section} - {self.subject} ({self.date})"



# events/models.py
from django.db import models

STATUS_CHOICES = (
    ('upcoming', 'Upcoming'),
    ('ongoing', 'Ongoing'),
    ('completed', 'Completed'),
    ('cancelled', 'Cancelled'),
)

CATEGORY_CHOICES = (
    ('academic', 'Academic'),
    ('sports', 'Sports'),
    ('cultural', 'Cultural'),
    ('meeting', 'Meeting'),
    ('holiday', 'Holiday'),
)

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_datetime = models.DateTimeField()
    end_datetime = models.DateTimeField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    location = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='upcoming')
    attendees_count = models.PositiveIntegerField(default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    



class Exam(models.Model):
    CLASS_CHOICES = [
        ('LKG', 'LKG'),
        ('UKG', 'UKG'),
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
        ('10', '10'),
        ('11', '11'),
        ('12', '12'),
    ]

    name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=10, choices=CLASS_CHOICES)
    subject = models.CharField(max_length=100)
    fees = models.CharField(max_length=10)
    start_time = models.TimeField()
    end_time = models.TimeField()
    event_date = models.DateField()

    def __str__(self):
        return self.name



class Fees(models.Model):
    fee_id = models.CharField(max_length=20)
    fee_type = models.CharField(max_length=50)
    class_name = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.fee_id


class Holiday(models.Model):
    holiday_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    holiday_type = models.CharField(max_length=50)
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return f"{self.holiday_id} - {self.name}"
    




class FeeCollection(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
    )

    FEE_TYPES = (
        ('Mess Fees', 'Mess Fees'),
        ('Exam Fees', 'Exam Fees'),
        ('Class Test', 'Class Test'),
        ('Transport Fees', 'Transport Fees'),
        ('Other', 'Other'),
    )

    CLASS_CHOICES = (
        ('LKG', 'LKG'),
        ('UKG', 'UKG'),
        ('1', '1'),
        ('2', '2'),
        ('3', '3'),
        ('4', '4'),
        ('5', '5'),
        ('6', '6'),
        ('7', '7'),
        ('8', '8'),
        ('9', '9'),
        ('10', '10'),
        ('11', '11'),
        ('12', '12'),
    )

    student_id = models.CharField(max_length=50, unique=True)
    student_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    student_class = models.CharField(max_length=5, choices=CLASS_CHOICES)  # updated with choices
    fee_type = models.CharField(max_length=50, choices=FEE_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    paid_date = models.DateField()

    def __str__(self):
        return f"{self.student_name} ({self.student_class})"





from django.conf import settings
import uuid







class Expense(models.Model):
    id = models.AutoField(primary_key=True)
    item_name = models.CharField(max_length=255)
    item_quantity = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_source = models.CharField(max_length=255)
    purchase_date = models.DateField()
    purchased_by = models.ForeignKey( settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name="expenses_made")
    payment_mode = models.CharField(max_length=50, choices=[
        ('cash', 'Cash'),
        ('credit', 'Credit Card'),
        ('online', 'Online Transfer'),
    ], default='cash')
    bill_number = models.CharField(max_length=100, blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, null=True)
    remarks = models.TextField(blank=True, null=True)
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="expenses_approved")
    attachments = models.FileField(upload_to='expense_bills/', blank=True, null=True)

    def __str__(self):
        return f"{self.item_name} - {self.amount}"



class Staff(models.Model):
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=100)
    mobilea = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.role})"

class Expense(models.Model):
    id = models.AutoField(primary_key=True)
    item_name = models.CharField(max_length=255)
    item_quantity = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    purchase_source = models.CharField(max_length=255)
    purchase_date = models.DateField()
    purchased_by = models.ForeignKey(TeacherDetail, on_delete=models.SET_NULL, null=True, related_name="expenses_made")
    payment_mode = models.CharField(max_length=50, choices=[
        ('cash', 'Cash'),
        ('credit', 'Credit Card'),
        ('online', 'Online Transfer'),
        ('Cheque','Cheque'),
        ('Bank Transfer','Bank Transfer'),
    ], default='cash')
    bill_number = models.CharField(max_length=100, blank=True, null=True)

    CATEGORY_CHOICES = [
    ('stationery', 'Stationery'),
    ('furniture', 'Furniture'),
    ('electronics', 'Electronics'),
    ('software', 'Software'),
    ('utilities', 'Utilities'),
    ('snacks', 'Snacks / Refreshments'),
    ('maintenance', 'Maintenance'),
    ('sports', 'Sports / Games'),
    ('lab_equipment', 'Lab Equipment'),
    ('books', 'Books / Library'),
    ('others', 'Others'),
]

    category = models.CharField(max_length=100,choices=CATEGORY_CHOICES,default='others')
    remarks = models.TextField(blank=True, null=True)
    APPROVED_BY_CHOICES = [
        ('HOD', 'HOD'),
        ('Accounts Department', 'Accounts Department'),
        ('PT Department', 'PT Department'),
        ('Principal', 'Principal'),
    ]
    approved_by = models.CharField( null=True, blank=True,choices=APPROVED_BY_CHOICES)
    attachments = models.FileField(upload_to='expense_bills/', blank=True, null=True)

    def __str__(self):
        return f"{self.item_name} - {self.amount}"

from teachers.models import TeacherDetail

class Salary(models.Model):
    teacher = models.OneToOneField(TeacherDetail, on_delete=models.CASCADE, related_name='salary')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=[
        ('paid','paid'),
        ('unpaid','unpaid')
    ], default='update status')

    def __str__(self):
        return f"{self.teacher.name} - {self.amount}"



