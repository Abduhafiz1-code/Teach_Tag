from django.shortcuts import render

# Create your views here.


# davomat/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Lesson, Attendance
from .serializers import LessonSerializer, AttendanceSerializer


class LessonListView(APIView):
    """
    GET  → barcha darslar
    POST → yangi dars yaratish
    """

    def get(self, request):
        # Teacher faqat o'z darslarini ko'radi
        if request.user.role == "teacher":
            lessons = Lesson.objects.filter(teacher=request.user)
        else:
            lessons = Lesson.objects.all()

        serializer = LessonSerializer(lessons, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = LessonSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(teacher=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AttendanceMarkView(APIView):
    """
    GET  → dars davomati ro'yxati
    POST → davomat belgilash
    """

    def get(self, request):
        lesson_id = request.query_params.get("lesson_id")

        if lesson_id:
            attendances = Attendance.objects.filter(lesson_id=lesson_id)
        else:
            attendances = Attendance.objects.all()

        serializer = AttendanceSerializer(attendances, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AttendanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
