from django.conf import settings
from django.http import HttpResponse


def react_app(request, *args, **kwargs):
    """Serve the built React SPA for any non-API/non-admin route."""
    index_path = settings.FRONTEND_DIST_DIR / "index.html"
    try:
        with open(index_path, encoding="utf-8") as f:
            return HttpResponse(f.read())
    except FileNotFoundError:
        return HttpResponse(
            "Frontend build not found. Run 'npm install && npm run build' "
            "inside the frontend/ directory, then reload.",
            status=501,
        )
