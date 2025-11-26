from django.db import models

# Create your models here.
class Teacher(models.Model):
    first_name = models.CharField(max_length=101)
    last_name = models.CharField(max_length=101)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.first_name


class Course(models.Model):
    title = models.CharField(max_length=101)
    description = models.TextField()
    name = models.CharField(max_length=101)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='courses')

    def __str__(self):
        return self.title


class Student(models.Model):
    first_name = models.CharField(max_length=101)
    last_name = models.CharField(max_length=101)
    email = models.EmailField(unique=True)
    total_score = models.IntegerField(default=0)

    def __str__(self):
        return self.first_name


class Achievement(models.Model):
    title = models.CharField(max_length=101)
    description = models.TextField()

    def __str__(self):
        return self.title


class StudentAchievement(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE)
    date_awarded = models.DateField()
    has_certificate = models.BooleanField(default=False)
    employed = models.BooleanField(default=False)

    def __str__(self):
        return self.student