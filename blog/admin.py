from django.contrib import admin

from .models import Category, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "featured", "is_published", "published_at")
    list_editable = ("featured", "is_published")
    list_filter = ("category", "is_published", "featured")
    search_fields = ("title", "content", "excerpt")
    prepopulated_fields = {"slug": ("title",)}
    date_hierarchy = "published_at"
    fieldsets = (
        (None, {"fields": ("title", "slug", "category", "excerpt", "content", "cover_image")}),
        ("Publishing", {"fields": ("author", "featured", "is_published", "published_at")}),
    )
