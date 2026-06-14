from django.shortcuts import render
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import get_user_model, authenticate
import json

from .models import Profile

User = get_user_model()


@csrf_exempt
def register(request):
	if request.method != "POST":
		return HttpResponseNotAllowed(["POST"])
	try:
		data = json.loads(request.body)
	except Exception:
		return HttpResponseBadRequest("Invalid JSON")

	username = data.get("username")
	email = data.get("email")
	password = data.get("password")
	is_teacher = data.get("is_teacher", False)

	if not username or not password:
		return JsonResponse({"ok": False, "error": "username and password required"}, status=400)

	if User.objects.filter(username=username).exists():
		return JsonResponse({"ok": False, "error": "username exists"}, status=400)

	user = User.objects.create_user(username=username, email=email, password=password)
	# profile created by signal in models.py; update is_teacher if provided
	try:
		profile = user.profile
		profile.is_teacher = bool(is_teacher)
		profile.save()
	except Exception:
		pass

	return JsonResponse({"ok": True, "user_id": user.id})


@csrf_exempt
def login_view(request):
	if request.method != "POST":
		return HttpResponseNotAllowed(["POST"])
	try:
		data = json.loads(request.body)
	except Exception:
		return HttpResponseBadRequest("Invalid JSON")

	username = data.get("username")
	password = data.get("password")
	if not username or not password:
		return JsonResponse({"ok": False, "error": "username and password required"}, status=400)

	user = authenticate(request, username=username, password=password)
	if user is None:
		return JsonResponse({"ok": False, "error": "invalid credentials"}, status=400)

	return JsonResponse({"ok": True, "user_id": user.id, "username": user.get_username()})


@csrf_exempt
def profile_view(request):
	# GET: ?user_id=    PUT: json {user_id, bio, is_teacher}
	if request.method == "GET":
		user_id = request.GET.get("user_id")
		if not user_id:
			return JsonResponse({"ok": False, "error": "user_id required"}, status=400)
		try:
			user = User.objects.get(pk=user_id)
		except User.DoesNotExist:
			return JsonResponse({"ok": False, "error": "user not found"}, status=404)
		profile = getattr(user, "profile", None)
		return JsonResponse({
			"ok": True,
			"user": {"id": user.id, "username": user.get_username(), "email": user.email},
			"profile": {"bio": profile.bio if profile else "", "is_teacher": profile.is_teacher if profile else False},
		})

	if request.method in ("PUT", "POST"):
		try:
			data = json.loads(request.body)
		except Exception:
			return HttpResponseBadRequest("Invalid JSON")

		user_id = data.get("user_id")
		if not user_id:
			return JsonResponse({"ok": False, "error": "user_id required"}, status=400)
		try:
			user = User.objects.get(pk=user_id)
		except User.DoesNotExist:
			return JsonResponse({"ok": False, "error": "user not found"}, status=404)

		bio = data.get("bio")
		is_teacher = data.get("is_teacher")
		profile = getattr(user, "profile", None)
		if profile is None:
			profile = Profile.objects.create(user=user)
		if bio is not None:
			profile.bio = bio
		if is_teacher is not None:
			profile.is_teacher = bool(is_teacher)
		profile.save()
		return JsonResponse({"ok": True})

	return HttpResponseNotAllowed(["GET", "PUT", "POST"])

