# davomat/serializers.py

from rest_framework import serializers
from .models import Lesson, Attendance


class LessonSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(source="group.name", read_only=True)
    teacher_name = serializers.CharField(source="teacher.get_full_name", read_only=True)

    class Meta:
        model = Lesson
        fields = [
            "id",
            "group",
            "group_name",
            "teacher",
            "teacher_name",
            "date",
            "topic",
        ]


class AttendanceSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(
        source="student.user.get_full_name", read_only=True
    )
    lesson_date = serializers.DateField(source="lesson.date", read_only=True)

    class Meta:
        model = Attendance
        fields = [
            "id",
            "lesson",
            "lesson_date",
            "student",
            "student_name",
            "status",
            "note",
        ]
