from django.contrib import admin
from django.shortcuts import redirect

from .models import Education, Highlight, PortfolioPage, Project


@admin.register(PortfolioPage)
class PortfolioPageAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {"fields": ("eyebrow", "heading", "subtitle", "experience_intro")}),
        (
            "Publications & Memberships",
            {
                "fields": (
                    "publications_text",
                    "publications_link_text",
                    "publications_link",
                    "memberships_text",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        return not PortfolioPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = PortfolioPage.load()
        return redirect("admin:portfolio_portfoliopage_change", obj.pk)


@admin.register(Highlight)
class HighlightAdmin(admin.ModelAdmin):
    list_display = ("title", "icon", "order")
    list_editable = ("order",)
    search_fields = ("title", "description")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "order", "created_at")
    list_editable = ("status", "order")
    list_filter = ("status",)
    search_fields = ("title", "description")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("degree", "institution", "order")
    list_editable = ("order",)
    search_fields = ("degree", "institution")
