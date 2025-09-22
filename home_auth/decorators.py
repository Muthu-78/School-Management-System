from django.shortcuts import redirect
from functools import wraps
from .models import Teacher

# Any authenticated teacher
def teacher_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        teacher_id = request.session.get('teacher_id')
        if not teacher_id:
            return redirect('teacher_login')
        try:
            teacher = Teacher.objects.get(id=teacher_id)
        except Teacher.DoesNotExist:
            return redirect('teacher_login')
        request.teacher = teacher  # Attach teacher object to request
        return view_func(request, *args, **kwargs)
    return wrapper

# Only admin teacher
def admin_teacher_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        teacher_id = request.session.get('teacher_id')
        if not teacher_id:
            return redirect('teacher_login')
        try:
            teacher = Teacher.objects.get(id=teacher_id)
        except Teacher.DoesNotExist:
            return redirect('teacher_login')
        if not teacher.is_admin:  # Add a boolean field `is_admin` in Teacher model
            return redirect('teacher_dashboard')  # Or show error page
        request.teacher = teacher
        return view_func(request, *args, **kwargs)
    return wrapper



from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    """
    Decorator to allow access only to admin users.
    Checks if request.user.is_staff or your custom admin logic.
    """
    def wrapper(request, *args, **kwargs):
        # Example 1: Using Django's built-in is_staff
        if not request.user.is_authenticated or not request.user.is_staff:
            messages.error(request, "You must be an admin to access this page.")
            return redirect('login')  # redirect to your login page

        return view_func(request, *args, **kwargs)
    
    return wrapper

from django.shortcuts import redirect
from django.contrib import messages
from student.models import Student

def student_required(view_func):
    """
    Decorator to allow access only to logged-in students.
    """
    def wrapper(request, *args, **kwargs):
        student_id = request.session.get('student_id')
        if not student_id:
            messages.error(request, "You must be logged in as a student to access this page.")
            return redirect('student_login')  # Replace with your student login URL
        
        # Optional: check if student exists and is verified
        try:
            student = Student.objects.get(id=student_id)
            if not student.is_verified:
                messages.error(request, "Your account is not verified yet.")
                return redirect('student_login')
        except Student.DoesNotExist:
            messages.error(request, "Student not found.")
            return redirect('student_login')

        return view_func(request, *args, **kwargs)

    return wrapper



























































































































































































































































































































































# from django.shortcuts import redirect
# from django.contrib import messages
# from functools import wraps



# def student_required(view_func):
#     @wraps(view_func)
#     def _wrapped_view(request, *args, **kwargs):
#         if request.user.is_authenticated and request.user.user_type == 'student':
#             return view_func(request, *args, **kwargs)
#         messages.error(request, "You don't have permission to access this page.")
#         return redirect('index')  # or a 'no_access' page if you create one
#     return _wrapped_view


# def admin_required(view_func):
#     @wraps(view_func)
#     def _wrapped_view(request, *args, **kwargs):
#         if request.user.is_authenticated and request.user.user_type == 'admin':
#             return view_func(request, *args, **kwargs)
#         messages.error(request, "Only admins can access this page.")
#         return redirect('index')
#     return _wrapped_view


# def teacher_required(view_func):
#     @wraps(view_func)
#     def _wrapped_view(request, *args, **kwargs):
#         if request.user.is_authenticated and request.user.user_type == 'teacher':
#             return view_func(request, *args, **kwargs)
#         messages.error(request, "Only teachers can access this page.")
#         return redirect('index')
#     return _wrapped_view


# from functools import wraps
# from django.shortcuts import redirect
# from django.contrib import messages

# def admin_or_teacher_required(view_func):
#     @wraps(view_func)
#     def _wrapped_view(request, *args, **kwargs):
#         if request.user.is_authenticated and request.user.user_type in ['admin', 'teacher']:
#             return view_func(request, *args, **kwargs)
#         # messages.error(request, "You don't have permission to access this page.")
#         return redirect('index')  # or any page you want unauthorized users to be redirected to
#     return _wrapped_view


# from django.shortcuts import redirect
# from django.contrib.auth.decorators import login_required
# from functools import wraps

# def student_or_teacher_required(view_func):
#     @wraps(view_func)
#     @login_required  # Ensure user is logged in first
#     def wrapper(request, *args, **kwargs):
#         if hasattr(request.user, 'is_student') and request.user.is_student:
#             return view_func(request, *args, **kwargs)
#         if hasattr(request.user, 'is_teacher') and request.user.is_teacher:
#             return view_func(request, *args, **kwargs)
#         return redirect('login')  # Or redirect to some "not authorized" page
#     return wrapper
