from django.db import models

class Group(models.Model):
    name = models.CharField(max_length=100, verbose_name="Guruh nomi")
    direction = models.CharField(max_length=100, verbose_name="Yo'nalishi")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE, related_name='students', verbose_name="Guruhi")
    first_name = models.CharField(max_length=100, verbose_name="Ismi")
    last_name = models.CharField(max_length=100, verbose_name="Familiyasi")
    age = models.IntegerField(verbose_name="Yoshi")
    email = models.EmailField(unique=True, verbose_name="Email manzili")
    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"