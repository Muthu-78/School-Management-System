from django.db import models

# Create your models here.
class Subject(models.Model):
    id = models.CharField(max_length=20, primary_key=True)  # Manually entered ID

    SUBJECT_CHOICES = [
        ('Math', 'Math'),
        ('Science', 'Science'),
        ('English', 'English'),
        ('Tamil', 'Tamil'),
        ('History', 'History'),
        ('Geography', 'Geography'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('Biology', 'Biology'),
        ('Computer', 'Computer'),
    ]
    name = models.CharField(max_length=100,choices=SUBJECT_CHOICES)

    CLASS_CHOICES=[
        ('LKG','LKG'),
        ('UKG','UKG'),
        ('1st','1st'),
        ('2nd','2nd'),
        ('3rd','3rd'),
        ('4th','4th'),
        ('5th','5th'),
        ('6th','6th'),
        ('7th','7th'),
        ('8th','8th'),
        ('9th','9th'),
        ('10th','10th'),
        ('11th','11th'),
        ('12th','12th'),

    ]

    class_number = models.CharField(max_length=10,choices=CLASS_CHOICES)

    def __str__(self):
        return self.name
    
