from rest_framework.generics import ListAPIView, RetrieveAPIView

from .models import Education, Highlight, PortfolioPage, Project
from .serializers import (
    EducationSerializer,
    HighlightSerializer,
    PortfolioPageSerializer,
    ProjectSerializer,
)


class PortfolioPageView(RetrieveAPIView):
    serializer_class = PortfolioPageSerializer

    def get_object(self):
        return PortfolioPage.load()


class HighlightListView(ListAPIView):
    serializer_class = HighlightSerializer
    pagination_class = None
    queryset = Highlight.objects.all()


class ProjectListView(ListAPIView):
    serializer_class = ProjectSerializer
    pagination_class = None
    queryset = Project.objects.all()


class EducationListView(ListAPIView):
    serializer_class = EducationSerializer
    pagination_class = None
    queryset = Education.objects.all()
