from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import CategoryListView, PostViewSet

router = DefaultRouter()
router.register("", PostViewSet, basename="post")

urlpatterns = [
    path("categories/", CategoryListView.as_view(), name="blog-categories"),
] + router.urls
