from django.contrib import admin
from django.utils.html import format_html
from .models import CareHome, ServiceType


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    """Admin for ServiceType (local database only)."""
    list_display = ["name", "slug", "description"]
    search_fields = ["name", "description"]
    prepopulated_fields = {"slug": ("name",)}
    ordering = ["name"]


@admin.register(CareHome)
class CareHomeAdmin(admin.ModelAdmin):
    """Admin interface for CareHome model (read-only from production DB)."""

    list_display = ["name", "address", "cqc_rating", "beds", "region", "phone"]
    list_filter = ["cqc_rating", "region", "local_authority"]
    search_fields = ["name", "address", "region", "local_authority", "provider_name"]
    readonly_fields = [
        "id",
        "name",
        "address",
        "postcode",
        "cqc_rating",
        "cqc_location_id",
        "cqc_provider_id",
        "phone",
        "email",
        "website",
        "region",
        "local_authority",
        "provider_name",
        "beds",
        "created_at",
        "updated_at",
    ]
    
    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "id",
                    "name",
                    "cqc_location_id",
                    "cqc_provider_id",
                    "address",
                    "postcode",
                    "region",
                    "local_authority",
                )
            },
        ),
        (
            "Contact Information",
            {
                "fields": (
                    "phone",
                    "email",
                    "website",
                    "has_phone",
                    "has_email",
                )
            },
        ),
        (
            "CQC & Ratings",
            {
                "fields": (
                    "cqc_rating",
                    "cqc_rating_score",
                    "last_inspection_date",
                    "next_inspection_date",
                )
            },
        ),
        (
            "Capacity & Operations",
            {
                "fields": (
                    "beds",
                    "occupancy_rate",
                    "staff_count",
                    "staff_ratio",
                )
            },
        ),
        (
            "Provider Information",
            {
                "fields": (
                    "provider_name",
                    "company_name",
                    "company_number",
                    "care_group_id",
                )
            },
        ),
        (
            "Audit",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                    "source_database",
                ),
                "classes": ("collapse",),
            },
        ),
    )

    def has_add_permission(self, request):
        """Disable adding care homes - read-only from production DB."""
        return False

    def has_change_permission(self, request, obj=None):
        """Disable editing care homes - read-only from production DB."""
        return False

    def has_delete_permission(self, request, obj=None):
        """Disable deleting care homes - read-only from production DB."""
        return False
