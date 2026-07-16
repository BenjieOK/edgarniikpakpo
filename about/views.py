from rest_framework.generics import RetrieveAPIView

from .models import AboutPage
from .serializers import AboutPageSerializer


class AboutPageView(RetrieveAPIView):
    serializer_class = AboutPageSerializer

    def get_object(self):
        return AboutPage.load()
