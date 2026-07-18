"""URL configuration for the NiiKpakpo project."""

from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve as serve_static

from .views import react_app

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("home.urls")),
    path("api/about/", include("about.urls")),
    path("api/portfolio/", include("portfolio.urls")),
    path("api/blog/", include("blog.urls")),
    path("api/contact/", include("contact.urls")),
]

# django.conf.urls.static.static() is a no-op whenever DEBUG=False, so it
# can't be used here — this app serves admin-uploaded media (hero slides,
# project screenshots, blog covers) straight off local disk in production
# too, since there's no S3/CDN in front of it.
urlpatterns += [
    re_path(r"^media/(?P<path>.*)$", serve_static, {"document_root": settings.MEDIA_ROOT}),
]

# Catch-all: let React Router handle every other path client-side.
# Must stay last, and must not shadow /admin, /api or /media (handled above).
urlpatterns += [
    re_path(r"^.*$", react_app, name="react-app"),
]
