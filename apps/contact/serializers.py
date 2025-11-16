"""Contact serializers for DRF API."""
from rest_framework import serializers
from .models import Contact


class ContactSerializer(serializers.ModelSerializer):
    """Serializer for Contact model."""

    region_name = serializers.CharField(source="region.name", read_only=True)
    care_home_name = serializers.CharField(source="care_home.name", read_only=True)

    class Meta:
        model = Contact
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "message",
            "region",
            "region_name",
            "care_home",
            "care_home_name",
            "is_read",
            "notes",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "is_read", "notes", "created_at", "updated_at"]

    def validate_email(self, value):
        """Validate email address."""
        if not value:
            raise serializers.ValidationError("Email is required.")
        return value

    def validate_message(self, value):
        """Validate message has minimum length."""
        if value and len(value.strip()) < 10:
            raise serializers.ValidationError(
                "Message must be at least 10 characters long."
            )
        return value


class ContactCreateSerializer(serializers.ModelSerializer):
    """Serializer for creating contacts (public API)."""

    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "message", "region", "care_home"]

    def validate_message(self, value):
        """Validate message has minimum length."""
        if value and len(value.strip()) < 10:
            raise serializers.ValidationError(
                "Message must be at least 10 characters long."
            )
        return value


