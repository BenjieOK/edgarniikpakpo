from django.contrib import admin
from django.shortcuts import redirect

from .models import AboutPage, AboutSection


class AboutSectionInline(admin.StackedInline):
    model = AboutSection
    extra = 1


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    inlines = [AboutSectionInline]
    fieldsets = (
        (None, {"fields": ("eyebrow", "heading", "intro", "quote")}),
        ("Homepage teaser", {"fields": ("home_teaser",)}),
        ("Media", {"fields": ("profile_image", "resume")}),
    )

    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = AboutPage.load()
        return redirect("admin:about_aboutpage_change", obj.pk)
