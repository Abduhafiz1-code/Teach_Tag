from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Payment
from django.contrib.auth import get_user_model

User = get_user_model()


@csrf_exempt
def create_payment(request):
	if request.method != "POST":
		return HttpResponseNotAllowed(["POST"])
	try:
		data = json.loads(request.body)
	except Exception:
		return HttpResponseBadRequest("Invalid JSON")

	user_id = data.get("user_id")
	amount = data.get("amount")
	currency = data.get("currency", "USD")
	transaction_id = data.get("transaction_id")

	if not user_id or amount is None:
		return JsonResponse({"ok": False, "error": "user_id and amount required"}, status=400)
	try:
		user = User.objects.get(pk=user_id)
	except User.DoesNotExist:
		return JsonResponse({"ok": False, "error": "user not found"}, status=404)

	payment = Payment.objects.create(user=user, amount=amount, currency=currency, transaction_id=transaction_id)
	return JsonResponse({"ok": True, "payment_id": payment.id})


@csrf_exempt
def list_payments(request):
	# GET: ?user_id=
	if request.method != "GET":
		return HttpResponseNotAllowed(["GET"])
	user_id = request.GET.get("user_id")
	if not user_id:
		return JsonResponse({"ok": False, "error": "user_id required"}, status=400)
	try:
		user = User.objects.get(pk=user_id)
	except User.DoesNotExist:
		return JsonResponse({"ok": False, "error": "user not found"}, status=404)

	payments = Payment.objects.filter(user=user).order_by("-created_at")
	data = []
	for p in payments:
		data.append({
			"id": p.id,
			"amount": str(p.amount),
			"currency": p.currency,
			"status": p.status,
			"transaction_id": p.transaction_id,
			"created_at": p.created_at.isoformat(),
		})
	return JsonResponse({"ok": True, "payments": data})


@csrf_exempt
def payment_detail(request, payment_id=None):
	# GET single payment by id
	if request.method != "GET":
		return HttpResponseNotAllowed(["GET"])
	if not payment_id:
		return JsonResponse({"ok": False, "error": "payment_id required"}, status=400)
	try:
		p = Payment.objects.get(pk=payment_id)
	except Payment.DoesNotExist:
		return JsonResponse({"ok": False, "error": "payment not found"}, status=404)

	return JsonResponse({
		"ok": True,
		"payment": {
			"id": p.id,
			"user_id": p.user_id,
			"amount": str(p.amount),
			"currency": p.currency,
			"status": p.status,
			"transaction_id": p.transaction_id,
			"created_at": p.created_at.isoformat(),
		},
	})

