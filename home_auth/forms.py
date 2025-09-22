# teacherapp/forms.py
from django import forms
from .models import Teacher


#Teacher Register Form

class TeacherRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Teacher
        fields = ['name', 'email', 'password', 'phone_number']


#Teacher Login Form


from django import forms

class TeacherLoginForm(forms.Form):
    teacher_id = forms.CharField(max_length=10, label="Teacher ID")
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")






from django import forms
from student.models import Student

# Step 1: Class choices (LKG → 12)
CLASS_CHOICES = [
    ('LKG', 'LKG'),
    ('UKG', 'UKG'),
] + [(str(i), f'Class {i}') for i in range(1, 13)]  # Classes 1 to 12

class StudentRegistrationForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput,
        label="Password"
    )
    student_class = forms.ChoiceField(
        choices=CLASS_CHOICES,
        label="Class"
    )
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),  # Calendar picker
        label="Date of Birth"
    )

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'email', 'password', 'student_class', 'date_of_birth']

    # Step 2: Custom Email Validation
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email.endswith('@gmail.com'):
            raise forms.ValidationError("Only Gmail addresses are allowed (must end with @gmail.com).")
        return email


# authentication/forms.py
from django import forms

class StudentLoginForm(forms.Form):
    student_id = forms.CharField(label="Student ID", max_length=20)
    email = forms.EmailField(label="Email")
    password = forms.CharField(widget=forms.PasswordInput, label="Password")




from django import forms

class ForgotPasswordForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class':'form-control', 'placeholder':'Enter your email'})
    )


class ResetPasswordForm(forms.Form):
    new_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
