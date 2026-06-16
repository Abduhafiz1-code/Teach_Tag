from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    # JWT token
    path("api/login/", TokenObtainPairView.as_view(), name="login"),
    path("api/refresh/", TokenRefreshView.as_view(), name="refresh"),
    # Applar
    path("api/accounts/", include("accounts.urls")),
    path("api/students/", include("students.urls")),
    path("api/attendance/", include("attendance.urls")),
]
