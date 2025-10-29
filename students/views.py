from rest_framework import generics
from .models import Student
from .serializers import StudentSerializer

# /api/students/  → supports GET (list) and POST (create)
class StudentListCreate(generics.ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

# /api/students/adults/  → supports GET only for age > 18
class AdultStudents(generics.ListAPIView):
    serializer_class = StudentSerializer

    def get_queryset(self):
        return Student.objects.filter(age__gt=18)
