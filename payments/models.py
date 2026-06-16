from django.conf import settings
from django.db import models


class Payment(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	amount = models.DecimalField(max_digits=10, decimal_places=2)
	currency = models.CharField(max_length=10, default="USD")
	STATUS_PENDING = "pending"
	STATUS_COMPLETED = "completed"
	STATUS_FAILED = "failed"
	STATUS_CHOICES = [
		(STATUS_PENDING, "Pending"),
		(STATUS_COMPLETED, "Completed"),
		(STATUS_FAILED, "Failed"),
	]
	status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
	transaction_id = models.CharField(max_length=255, blank=True, null=True)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"Payment {self.pk} - {self.user} - {self.amount} {self.currency}"
