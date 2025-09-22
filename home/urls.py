from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from home_auth import views as home_auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("home_auth.urls")),
    path('school/', include("school.urls")),
    path('student/', include("student.urls")),
    path('management/', include("management.urls")),
    path('others/', include('others.urls')),
    path('subjects/', include('subjects.urls')),
    path('departments/', include('departments.urls')),
    path('teachers/', include("teachers.urls")),
    path('student-pages/', include("student_pages.urls")),

    # path('interface/',include("interface.urls")),
]


# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
