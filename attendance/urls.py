# davomat/urls.py

from django.urls import path
from .views import LessonListView, AttendanceMarkView

urlpatterns = [
    path("lessons/", LessonListView.as_view(), name="lesson-list"),
    path("mark/", AttendanceMarkView.as_view(), name="attendance-mark"),
]
