from django.urls import path

from .views import ExpertiseAreaListView, HeroSlideListView, SiteSettingsView

urlpatterns = [
    path("site-settings/", SiteSettingsView.as_view(), name="site-settings"),
    path("hero-slides/", HeroSlideListView.as_view(), name="hero-slides"),
    path("expertise-areas/", ExpertiseAreaListView.as_view(), name="expertise-areas"),
]
