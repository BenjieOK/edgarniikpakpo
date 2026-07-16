from django.urls import path

from .views import EducationListView, HighlightListView, PortfolioPageView, ProjectListView

urlpatterns = [
    path("", PortfolioPageView.as_view(), name="portfolio-page"),
    path("highlights/", HighlightListView.as_view(), name="portfolio-highlights"),
    path("projects/", ProjectListView.as_view(), name="portfolio-projects"),
    path("education/", EducationListView.as_view(), name="portfolio-education"),
]
