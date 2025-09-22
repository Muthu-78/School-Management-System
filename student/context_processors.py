# student/context_processors.py
from .models import Student

def student_context(request):
    student = None
    if request.session.get("student_id"):
        try:
            student = Student.objects.get(student_id=request.session["student_id"])
        except Student.DoesNotExist:
            student = None
    return {
        "student": student
    }
