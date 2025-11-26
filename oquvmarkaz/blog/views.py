from .models import Teacher, Course, Student, Achievement, StudentAchievement
from .serializers import TeacherSerializer, CourseSerializer, StudentSerializer, AchievementSerializer, StudentAchievementSerializer
from rest_framework.generics import ListCreateAPIView
class TeacherListCreateAPIView(ListCreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer

class CourseListCreateAPIView(ListCreateAPIView):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

class StudentListCreateAPIView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class AchievementListCreateAPIView(ListCreateAPIView):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer

class StudentAchievementListCreateAPIView(ListCreateAPIView):
    queryset = StudentAchievement.objects.all()
    serializer_class = StudentAchievementSerializer


