import os
import sys
import django

# Ensure project root is on sys.path
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from payments.models import Payment

User = get_user_model()

u = User.objects.first()
if not u:
    print('no user found')
else:
    p = Payment.objects.create(user=u, amount=10.50, currency='USD', transaction_id='tx123')
    print('created payment', p.id)
