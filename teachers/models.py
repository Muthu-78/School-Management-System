from django.db import models
from subjects.models import Subject  # Correct import
from home_auth.models import Teacher as BaseTeacher
from django.conf import settings

class TeacherDetail(models.Model):
    teacher = models.OneToOneField(BaseTeacher, on_delete=models.CASCADE, related_name='detail')

    CLASS_CHOICES = [
        ('LKG', 'LKG'),
        ('UKG', 'UKG'),
        ('1', '1st'),
        ('2', '2nd'),
        ('3', '3rd'),
        ('4', '4th'),
        ('5', '5th'),
        ('6', '6th'),
        ('7', '7th'),
        ('8', '8th'),
        ('9', '9th'),
        ('10', '10th'),
        ('11', '11th'),
        ('12', '12th'),
    ]

    SECTION_CHOICES = [
        ('A', 'A'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
    ]

    # teacher_id = models.CharField(max_length=20, unique=True)
    # name = models.CharField(max_length=255)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    dob = models.DateField(null=True, blank=True)
    # mobile_number = models.CharField(max_length=15)
    # email = models.EmailField(unique=True,null=True)
    address = models.TextField()
    city = models.CharField(max_length=50, null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    zip_code = models.CharField(max_length=10, null=True, blank=True)
    country = models.CharField(max_length=50, null=True, blank=True)
    image = models.ImageField(upload_to='teacher_images/', null=True, blank=True)
    class_assigned = models.CharField(max_length=50, choices=CLASS_CHOICES)
    section = models.CharField(max_length=10, choices=SECTION_CHOICES)
    subjects = models.ManyToManyField(Subject)  # Correct relation
    joining_date = models.DateField(null=True, blank=True)
    qualification = models.CharField(max_length=200, null=True, blank=True)
    experience = models.IntegerField(null=True, blank=True)


    def __str__(self):
        return self.teacher.name
