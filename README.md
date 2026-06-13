<<<<<<< Updated upstream
# Teach_Tag

Phase 1: MODELS
├── accounts/models.py   → CustomUser (role, phone, photo)
├── students/models.py   → Group, Student (coin)
├── davomat/models.py    → Lesson, Attendance
├── makemigrations
└── migrate, +

=======
"# Teach_Tag"

# Teach_Tag

CustomUser degan model kerak biz uchun hozir shunday model menga kerak bo'lmoqda, modellarim uchun va singup va log in uchun ham

Phase 1: MODELS
├── accounts/models.py   → CustomUser (role, phone, photo)
├── students/models.py   → Group, Student (coin)
├── davomat/models.py    → Lesson, Attendance
├── makemigrations
└── migrate

>>>>>>> Stashed changes
Phase 2: ADMIN
├── accounts/admin.py    → CustomUser ro'yxatga olish
├── students/admin.py    → Group, Student
├── davomat/admin.py     → Lesson, Attendance
└── superuser yaratish → test qilish

Phase 3: DRF SOZLASH
├── pip install djangorestframework
├── pip install djangorestframework-simplejwt
├── settings.py          → REST_FRAMEWORK, SIMPLE_JWT
└── config/urls.py       → /api/login/, /api/refresh/

Phase 4: ACCOUNTS APP
├── serializers.py       → RegisterSerializer, UserSerializer
├── permissions.py       → IsTeacher, IsAdmin, IsStudent
├── views.py             → RegisterView, ProfileView
└── urls.py              → /api/accounts/register/
                           /api/accounts/profile/

Phase 5: STUDENTS APP
├── serializers.py       → GroupSerializer, StudentSerializer
├── views.py             → GroupList, StudentList, StudentDetail
└── urls.py              → /api/students/
                           /api/students/<id>/
                           /api/groups/

Phase 6: DAVOMAT APP
├── serializers.py       → LessonSerializer, AttendanceSerializer
├── views.py             → LessonList, AttendanceView
└── urls.py              → /api/davomat/lessons/
                           /api/davomat/mark/

Phase 7: PERMISSIONS & SECURITY
├── Har bir view ga permission qo'shish
├── Teacher → faqat o'z guruhi
├── Student → faqat o'zi
└── Admin/Manager → hammasi

Phase 8: TEST
├── Postman/Thunder Client → har endpoint test
├── Token olish → login
├── Token bilan request → himoyalangan endpointlar
└── Role tekshirish → har rol uchun test
