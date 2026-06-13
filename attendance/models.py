from django.db import models
from students.models import Student, Group
from accounts.models import CustomUser


class Lesson(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name="lessons")
    teacher = models.ForeignKey(
        CustomUser,
        on_delete=models.SET_NULL,
        null=True,
        related_name="lessons",
        limit_choices_to={"role": "teacher"},
    )
    date = models.DateField()
    topic = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.group} | {self.date}"

    class Meta:
        verbose_name = "Dars"
        verbose_name_plural = "Darslar"
        ordering = ["-date"]


class Attendance(models.Model):
    class Status(models.TextChoices):
        PRESENT = "present", "Keldi"
        ABSENT = "absent", "Kelmadi"
        LATE = "late", "Kech keldi"
        EXCUSED = "excused", "Sababli"

    lesson = models.ForeignKey(
        Lesson, on_delete=models.CASCADE, related_name="attendances"
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="attendances"
    )
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.ABSENT
    )
    note = models.CharField(max_length=255, blank=True)
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("lesson", "student")
        verbose_name = "Davomat"
        verbose_name_plural = "Davomatlar"

    def __str__(self):
        return f"{self.student} — {self.lesson.date} — {self.status}"
