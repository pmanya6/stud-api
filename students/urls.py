from django.urls import path
from .views import StudentListCreate, AdultStudents

urlpatterns = [
    path('students/', StudentListCreate.as_view(), name='student-list'),
    path('students/adults/', AdultStudents.as_view(), name='adult-students'),
]
