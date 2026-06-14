"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from accounts import views as accounts_views
from payments import views as payments_views
from django.conf import settings
from django.http import FileResponse, Http404
import os

urlpatterns = [
    path('admin/', admin.site.urls),

    # Accounts API
    path('api/accounts/register/', accounts_views.register, name='api-register'),
    path('api/accounts/login/', accounts_views.login_view, name='api-login'),
    path('api/accounts/profile/', accounts_views.profile_view, name='api-profile'),

    # Payments API
    path('api/payments/create/', payments_views.create_payment, name='api-payments-create'),
    path('api/payments/list/', payments_views.list_payments, name='api-payments-list'),
    path('api/payments/<int:payment_id>/', payments_views.payment_detail, name='api-payments-detail'),

    # Quick frontend test pages (DEV only)
    path('test-ui/', lambda request: FileResponse(open(os.path.join(settings.BASE_DIR, 'frontend_test', 'index.html'), 'rb'), content_type='text/html')),
    path('frontend_test/app.js', lambda request: FileResponse(open(os.path.join(settings.BASE_DIR, 'frontend_test', 'app.js'), 'rb'), content_type='application/javascript')),
]
