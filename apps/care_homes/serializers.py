from rest_framework import serializers
from .models import CareHome, ServiceType


class ServiceTypeSerializer(serializers.ModelSerializer):
    """Serializer for ServiceType model."""

    class Meta:
        model = ServiceType
        fields = ["id", "name", "slug", "description"]
        read_only_fields = ["id"]


class CareHomeListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for care home list views."""

    class Meta:
        model = CareHome
        fields = [
            "id",
            "slug",
            "name",
            "address",
            "town",
            "phone",
            "email",
            "website",
            "cqc_rating",
            "number_of_beds",
            "featured",
            "primary_service_type",
        ]
        read_only_fields = ["id"]


class CareHomeDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for care home detail views."""

    service_types = ServiceTypeSerializer(many=True, read_only=True)

    class Meta:
        model = CareHome
        fields = "__all__"
        depth = 1


class FeaturedCareHomesSerializer(serializers.ModelSerializer):
    """Serializer for featured care homes."""

    class Meta:
        model = CareHome
        fields = [
            "id",
            "slug",
            "name",
            "address",
            "town",
            "phone",
            "email",
            "website",
            "cqc_rating",
            "number_of_beds",
            "number_of_residents",
            "year_established",
            "description",
            "facilities",
            "featured",
            "primary_service_type",
        ]
        read_only_fields = ["id"]
