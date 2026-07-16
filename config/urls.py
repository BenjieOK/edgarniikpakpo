"""URL configuration for the NiiKpakpo project."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path

from .views import react_app

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("home.urls")),
    path("api/about/", include("about.urls")),
    path("api/portfolio/", include("portfolio.urls")),
    path("api/blog/", include("blog.urls")),
    path("api/contact/", include("contact.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Catch-all: let React Router handle every other path client-side.
# Must stay last, and must not shadow /admin, /api or /media (handled above).
urlpatterns += [
    re_path(r"^.*$", react_app, name="react-app"),
]
