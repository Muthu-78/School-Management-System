# home_auth/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import PasswordResetToken
from django.core.mail import send_mail
from django.conf import settings

@receiver(post_save, sender=PasswordResetToken)
def send_reset_email(sender, instance, created, **kwargs):
    if created:
        reset_link = f"http://127.0.0.1:8000/reset-password/?uid={instance.user_id}&type={instance.user_type}&token={instance.token}"
        subject = "Password Reset Request"
        message = f"Hi! Click the link to reset your password: {reset_link}"
        recipient = None

        # Get email based on user type
        if instance.user_type == 'student':
            from student.models import Student
            recipient = Student.objects.get(id=instance.user_id).email
        else:
            from teachers.models import Teacher
            recipient = Teacher.objects.get(id=instance.user_id).email

        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [recipient])
