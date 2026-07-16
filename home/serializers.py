from rest_framework import serializers

from .models import ExpertiseArea, HeroSlide, SiteSettings


class SiteSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = SiteSettings
        fields = [
            "site_name",
            "full_name",
            "logo",
            "email",
            "address",
            "facebook_url",
            "twitter_url",
            "instagram_url",
            "tiktok_url",
            "linkedin_url",
            "copyright_text",
            "cta_heading",
            "cta_text",
            "cta_button_text",
            "cta_button_link",
        ]


class HeroSlideSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroSlide
        fields = ["id", "title", "description", "button_text", "button_link", "image", "order"]


class ExpertiseAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExpertiseArea
        fields = ["id", "title", "description", "icon"]
