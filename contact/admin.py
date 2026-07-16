from django.contrib import admin

from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "phone", "is_read", "created_at")
    list_editable = ("is_read",)
    list_filter = ("is_read", "created_at")
    search_fields = ("first_name", "last_name", "email", "phone", "message")
    readonly_fields = ("first_name", "last_name", "phone", "email", "message", "created_at")

    def has_add_permission(self, request):
        # Messages only ever arrive through the public contact form.
        return False
