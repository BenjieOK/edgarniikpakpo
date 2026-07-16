from rest_framework import serializers

from .models import AboutPage, AboutSection


class AboutSectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutSection
        fields = ["id", "heading", "body"]


class AboutPageSerializer(serializers.ModelSerializer):
    sections = AboutSectionSerializer(many=True, read_only=True)

    class Meta:
        model = AboutPage
        fields = [
            "eyebrow",
            "heading",
            "intro",
            "quote",
            "home_teaser",
            "profile_image",
            "resume",
            "sections",
        ]
