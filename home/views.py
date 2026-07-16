from rest_framework.generics import ListAPIView, RetrieveAPIView

from .models import ExpertiseArea, HeroSlide, SiteSettings
from .serializers import ExpertiseAreaSerializer, HeroSlideSerializer, SiteSettingsSerializer


class SiteSettingsView(RetrieveAPIView):
    serializer_class = SiteSettingsSerializer

    def get_object(self):
        return SiteSettings.load()


class HeroSlideListView(ListAPIView):
    serializer_class = HeroSlideSerializer
    pagination_class = None
    queryset = HeroSlide.objects.filter(is_active=True)


class ExpertiseAreaListView(ListAPIView):
    serializer_class = ExpertiseAreaSerializer
    pagination_class = None
    queryset = ExpertiseArea.objects.all()
