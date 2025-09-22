from django.db import models
from django.utils.text import slugify
from django.contrib.auth.hashers import make_password


class Parent(models.Model):
    father_name = models.CharField(max_length=100)
    father_occupation = models.CharField(max_length=100)
    father_mobile = models.CharField(max_length=10)
    father_email = models.EmailField(max_length=100)
    mother_name = models.CharField(max_length=100)
    mother_occupation = models.CharField(max_length=100)
    mother_email = models.EmailField(max_length=100)
    mother_mobile = models.CharField(max_length=10)
    present_address = models.TextField()
    permanent_address = models.TextField()

    def __str__(self) -> str:
        return f"{self.father_name} & {self.mother_name}"


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=100, blank=True, null=True,unique=True)

    # ✅ unique email required
    email = models.EmailField(max_length=255,default="test@example.com")

    # ✅ password hashing supported
    password = models.CharField(max_length=255, null=True, blank=True)

    gender = models.CharField(
        max_length=10,
        choices=[('Male', 'Male'), ('Female', 'Female'), ('Others', 'Others')],
        blank=True, null=True
    )

    date_of_birth = models.DateField(blank=True, null=True)

    student_class = models.CharField(max_length=100)
    religion = models.CharField(max_length=20, blank=True, null=True)
    joining_date = models.DateField(blank=True, null=True)
    mobile_number = models.CharField(max_length=15, blank=True, null=True)
    admission_number = models.CharField(max_length=15, blank=True, null=True)
    section = models.CharField(max_length=15, blank=True, null=True)
    student_image = models.ImageField(upload_to='student/', blank=True, null=True)

    parent = models.ForeignKey(Parent, on_delete=models.CASCADE, blank=True, null=True)

    # ✅ use string references to avoid circular import
    transport_route = models.ForeignKey(
        "others.Transport",
        on_delete=models.SET_NULL,
        null=True, blank=True
    )
    hostel_room = models.ForeignKey(
        "others.Hostel",
        on_delete=models.SET_NULL,
        null=True, blank=True
    )

    is_verified = models.BooleanField(default=False)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def save(self, *args, **kwargs):
        # ✅ hash password if not already hashed
        if self.password and not self.password.startswith('pbkdf2_'):
            self.password = make_password(self.password)

        # ✅ auto-generate slug
        if not self.slug:
            self.slug = slugify(f"{self.first_name}-{self.last_name}-{self.student_id}")

        super(Student, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"
