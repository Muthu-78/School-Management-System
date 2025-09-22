from django.contrib import admin
from django import forms
from .models import Teacher

# Prefix for teacher IDs
PREFIX = 'BAVTID'

class TeacherAdminForm(forms.ModelForm):
    # Admin enters only the numeric part of the teacher ID
    number_part = forms.CharField(max_length=4, required=True, label="Teacher Number")

    class Meta:
        model = Teacher
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()
        number = cleaned_data.get('number_part')
        if number:
            full_id = f"{PREFIX}{number.zfill(3)}"
            if Teacher.objects.filter(teacher_id=full_id).exists():
                raise forms.ValidationError("This Teacher ID already exists.")
        return cleaned_data

    def save(self, commit=True):
        instance = super().save(commit=False)
        number = self.cleaned_data.get('number_part')
        instance.teacher_id = f"{PREFIX}{number.zfill(3)}"  # zero-pad to 3 digits
        if commit:
            instance.save()
            self.save_m2m()
        return instance

class TeacherAdmin(admin.ModelAdmin):
    form = TeacherAdminForm
    list_display = ('teacher_id', 'name', 'email', 'phone_number', 'is_verified','is_admin')
    search_fields = ('name', 'email', 'teacher_id')
    list_filter = ('is_verified',)
    ordering = ('name',)
    fieldsets = (
        (None, {'fields': ('name', 'email', 'password', 'phone_number', 'teacher_id', 'is_verified', 'is_admin')}),
        ('Admin ID Assignment', {'fields': ('number_part',)}),
    )


# Register the model with the admin site
admin.site.register(Teacher, TeacherAdmin)
