from django.urls import path
from .views import *

urlpatterns = [
    path('teacher/', TeacherListApiView.as_view()),
    path('coursecreate/', CourseCreateApiView.as_view()),
    path('lesson_edit/', LessonUpdateApiView.as_view()),
    path('student_delete/', StudentDeleteApiView.as_view()),
    path('enrollment_detail/', EnrollmentDetailApiView.as_view()),
]