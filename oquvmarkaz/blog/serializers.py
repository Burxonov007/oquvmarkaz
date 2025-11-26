from  rest_framework import serializers
from .models import Teacher, Course, Student, Achievement, StudentAchievement
class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ["__all__"]

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["__all__"]

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ["__all__"]


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ["__all__"]


class StudentAchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentAchievement
        fields = ["__all__"]

