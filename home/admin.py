from django.contrib import admin
from django.shortcuts import redirect

from .models import ExpertiseArea, HeroSlide, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Brand", {"fields": ("site_name", "full_name", "logo")}),
        ("Contact details", {"fields": ("email", "address")}),
        (
            "Social links",
            {
                "fields": (
                    "facebook_url",
                    "twitter_url",
                    "instagram_url",
                    "tiktok_url",
                    "linkedin_url",
                )
            },
        ),
        ("Footer", {"fields": ("copyright_text",)}),
        (
            "Homepage call-to-action",
            {"fields": ("cta_heading", "cta_text", "cta_button_text", "cta_button_link")},
        ),
    )

    def has_add_permission(self, request):
        # Singleton: only allow adding if no row exists yet.
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Skip the list page and go straight to the (only) settings object.
        obj = SiteSettings.load()
        return redirect("admin:home_sitesettings_change", obj.pk)


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", "created_at")
    list_editable = ("order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    fieldsets = (
        (None, {"fields": ("title", "description")}),
        ("Call to action", {"fields": ("button_text", "button_link")}),
        ("Media & ordering", {"fields": ("image", "order", "is_active")}),
    )


@admin.register(ExpertiseArea)
class ExpertiseAreaAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order")
    list_editable = ("order",)
    search_fields = ("title", "description")
