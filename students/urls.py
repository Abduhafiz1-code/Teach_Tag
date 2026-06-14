from django.urls import path
from .views import StudentList, StudentDetail, GroupList

urlpatterns = [
    path('api/groups/', GroupList.as_view(), name='group-list'),
    path('api/students/', StudentList.as_view(), name='student-list'),
    path('api/students/<int:pk>/', StudentDetail.as_view(), name='student-detail'),
]