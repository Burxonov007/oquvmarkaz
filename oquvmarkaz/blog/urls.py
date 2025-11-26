from django.urls import path
from .views import TeacherListCreateAPIView, CourseListCreateAPIView, StudentListCreateAPIView, \
    AchievementListCreateAPIView, StudentAchievementListCreateAPIView

urlpatterns = [
    path('TeacherListCreateAPIView/', TeacherListCreateAPIView.as_view()),
    path('CourseListCreateAPIView/', CourseListCreateAPIView.as_view()),
    path('StudentListCreateAPIView/', StudentListCreateAPIView.as_view()),
    path('AchievementListCreateAPIView/', AchievementListCreateAPIView.as_view()),
    path('StudentAchievementListCreateAPIView/', StudentAchievementListCreateAPIView.as_view()),
]



