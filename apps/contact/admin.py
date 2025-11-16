"""Contact admin configuration."""
from django.contrib import admin
from .models import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    """Admin configuration for Contact model."""

    list_display = ["name", "email", "phone", "region", "is_read", "created_at"]
    list_filter = ["is_read", "region", "created_at"]
    search_fields = ["name", "email", "phone", "message"]
    readonly_fields = ["created_at", "updated_at"]
    date_hierarchy = "created_at"
    list_editable = ["is_read"]
    fieldsets = (
        (
            "Contact Information",
            {
                "fields": ("name", "email", "phone", "message"),
            },
        ),
        (
            "Related Information",
            {
                "fields": ("region", "care_home"),
            },
        ),
        (
            "Status",
            {
                "fields": ("is_read", "notes"),
            },
        ),
        (
            "Audit Information",
            {
                "fields": ("created_at", "updated_at"),
                "classes": ("collapse",),
            },
        ),
    )


