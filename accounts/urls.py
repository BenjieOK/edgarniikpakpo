from django.urls import path

from .views import csrf, login_view

urlpatterns = [
    path("csrf/", csrf, name="auth-csrf"),
    path("login/", login_view, name="auth-login"),
]
