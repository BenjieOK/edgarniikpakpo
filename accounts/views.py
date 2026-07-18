import json

from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST

# Plain Django views (not DRF) on purpose: DRF's CSRF enforcement only
# kicks in via SessionAuthentication, which this project disables globally
# (see REST_FRAMEWORK in settings.py) so its other, public, unauthenticated
# endpoints aren't hit with a CSRF check they don't need. This view creates
# a real session, so it needs Django's normal CsrfViewMiddleware protection.


@require_GET
@ensure_csrf_cookie
def csrf(request):
    """Sets the csrftoken cookie so the frontend can send it back on login."""
    return JsonResponse({"detail": "ok"})


@require_POST
def login_view(request):
    try:
        payload = json.loads(request.body)
    except (ValueError, TypeError):
        return JsonResponse({"detail": "Invalid request."}, status=400)

    username = (payload.get("username") or "").strip()
    password = payload.get("password") or ""

    user = authenticate(request, username=username, password=password)
    # A valid-but-non-staff account is rejected with the same generic
    # message as a wrong password, so the response never reveals whether
    # a matching account exists.
    if user is None or not user.is_staff:
        return JsonResponse({"detail": "Invalid username or password."}, status=400)

    login(request, user)
    return JsonResponse({"detail": "ok", "redirect": "/admin/"})
