# accounts/decorators.py

from django.shortcuts import redirect
from functools import wraps
from .utils import is_student, is_teacher, is_admin

def teacher_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if is_teacher(request.user):
            return view_func(request, *args, **kwargs)
        return redirect('exam')  # redirect to exam if not teacher
    return wrapper
