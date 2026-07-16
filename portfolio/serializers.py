from rest_framework import serializers

from .models import Education, Highlight, PortfolioPage, Project


class PortfolioPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PortfolioPage
        fields = [
            "eyebrow",
            "heading",
            "subtitle",
            "experience_intro",
            "publications_text",
            "publications_link_text",
            "publications_link",
            "memberships_text",
        ]


class HighlightSerializer(serializers.ModelSerializer):
    class Meta:
        model = Highlight
        fields = ["id", "title", "description", "icon"]


class ProjectSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Project
        fields = ["id", "title", "description", "status", "status_display"]


class EducationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Education
        fields = ["id", "degree", "institution", "details"]
