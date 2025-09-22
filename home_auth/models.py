from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.crypto import get_random_string
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth.hashers import make_password

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=256)  # we'll hash it later
    phone_number = models.CharField(max_length=15)

    teacher_id = models.CharField(max_length=10, unique=True, null=True, blank=True)
    is_verified = models.BooleanField(default=False)  # admin will set this later
    is_admin = models.BooleanField(default=False)

    def save(self,*args,**kwargs):
        if not self.password.startswith('pdkdf2_'):
            self.password=make_password(self.password)
        super().save(*args,**kwargs)


    def __str__(self):
        return self.name



from django.db import models
from django.utils import timezone


class PasswordResetToken(models.Model):
    user_id = models.IntegerField()  # store id of user
    user_type = models.CharField(
        max_length=10,
        choices=(('student', 'Student'), ('teacher', 'Teacher'))
    )
    token = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(default=timezone.now)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user_type} - {self.user_id}"

    def get_user(self):
        """
        Dynamically fetch related Student or Teacher object 
        without circular import issues
        """
        from django.apps import apps  # ✅ lazy import fixes circular import
        if self.user_type == "student":
            Student = apps.get_model("student", "Student")
            return Student.objects.filter(id=self.user_id).first()
        elif self.user_type == "teacher":
            Teacher = apps.get_model("teachers", "Teacher")
            return Teacher.objects.filter(id=self.user_id).first()
        return None




# class CustomUser(AbstractUser):
#     USER_TYPE_CHOICES = (
#         ('student', 'Student'),
#         ('teacher', 'Teacher'),
#         ('admin', 'Admin'),
#      )
#     user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
#     username = models.CharField(max_length=50,unique=True)
#     email = models.EmailField(max_length=100, unique=True)
#     first_name=models.CharField(max_length=100,blank=True)
#     last_name=models.CharField(max_length=30,blank=True)
    
#     is_authorized=models.BooleanField(default=False)
#     is_student=models.BooleanField(default=True)
#     is_admin=models.BooleanField(default=False)
#     is_teacher=models.BooleanField(default=False)



#     groups = models.ManyToManyField(
#         'auth.Group',
#         related_name="customuser_groups",
#         blank=True
#     )

#     user_permissions=models.ManyToManyField(
#         'auth.Permission',
#         related_name="customuser_permissions",
#         blank=True
#     )
     
#     def __str__(self):
#         return self.username



# class PasswordResetRequest(models.Model):
#     def generate_token():
#         return get_random_string(32)
#     user=models.ForeignKey('CustomUser',on_delete=models.CASCADE)
#     email=models.EmailField()
#     token=models.CharField(max_length=32, default=generate_token, editable=False,unique=True)
#     created_at=models.DateTimeField(auto_now_add=True)


#     #define token validity period ( eg: 1 hour )
#     TOKEN_VALIDITY_PERIOD = timezone.timedelta(hours=1)

#     def is_valid(self):
#         expiry_time=self.created_at + self.TOKEN_VALIDITY_PERIOD
#         return timezone.now() <= expiry_time
    
#     def send_reset_email(self):
#         reset_link = f"http://localhost:8000/reset-password/{self.token}/"
#         send_mail(
#             "Password Reset Request",
#             f' Click the following link to reset your password: {reset_link}',
#             settings.DEFAULT_FROM_EMAIL,
#             [self.email],
#             fail_silently=False,)
    
