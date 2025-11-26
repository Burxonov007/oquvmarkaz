from django.contrib import admin
from .models import Teacher, Course, Student, Achievement, StudentAchievement
# Register your models here.
admin.site.register(Teacher)
admin.site.register(Course)
admin.site.register(Student)
admin.site.register(Achievement)
admin.site.register(StudentAchievement)

