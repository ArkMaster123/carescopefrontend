from rest_framework import viewsets, status, permissions, filters as drf_filters
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from django_filters import rest_framework as filters
from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework.response import Response

from .models import CareHome, ServiceType
from .serializers import (
    CareHomeListSerializer,
    CareHomeDetailSerializer,
    FeaturedCareHomesSerializer,
    ServiceTypeSerializer,
)


class CareHomeFilter(filters.FilterSet):
    """Custom filter set for care homes."""

    name = filters.CharFilter(lookup_expr="name__icontains")
    address = filters.CharFilter(lookup_expr="address__icontains")
    cqc_rating = filters.CharFilter()
    service_types = filters.ModelMultipleChoiceFilter(
        field_name="service_types", to_field_name="service_types__slug", conjoined=True
    )
    region = filters.CharFilter(method="filter_by_region")
    county = filters.CharFilter(method="filter_by_county")
    town = filters.CharFilter(method="filter_by_town")
    featured = filters.BooleanFilter()
    is_active = filters.BooleanFilter()

    class Meta:
        model = CareHome
        fields = [
            "name",
            "address",
            "cqc_rating",
            "service_types",
            "region",
            "county",
            "town",
            "featured",
            "is_active",
        ]

    def filter_by_region(self, queryset, name, value):
        """Filter care homes by region."""
        return queryset.filter(town__county__region__slug=value)

    def filter_by_county(self, queryset, name, value):
        """Filter care homes by county."""
        return queryset.filter(town__county__slug=value)

    def filter_by_town(self, queryset, name, value):
        """Filter care homes by town."""
        return queryset.filter(town__slug=value)


class CareHomeViewSet(viewsets.ModelViewSet):
    """ViewSet for CareHome model with CRUD operations."""

    queryset = CareHome.objects.select_related("town__county__region").prefetch_related("service_types")
    serializer_class = CareHomeListSerializer
    filterset_class = CareHomeFilter
    lookup_field = "slug"
    search_fields = ["name", "address", "town__name"]
    ordering_fields = ["name", "cqc_rating", "featured"]
    filter_backends = [DjangoFilterBackend, drf_filters.SearchFilter, drf_filters.OrderingFilter]

    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == "retrieve":
            return CareHomeDetailSerializer
        return CareHomeListSerializer

    def get_permissions(self):
        """Allow read-only access for unauthenticated users."""
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny]
        return [permissions.IsAuthenticated]

    @action(detail=False, methods=["get"], url_path="featured")
    def featured(self, request):
        """Get featured care homes for homepage."""
        featured_homes = self.queryset.filter(featured=True)[:6]
        serializer = FeaturedCareHomesSerializer(featured_homes, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"], url_path="contact-info")
    def contact_info(self, request, pk=None):
        """Get contact information for a care home."""
        care_home = self.get_object()
        data = {
            "name": care_home.name,
            "phone": care_home.phone,
            "email": care_home.email,
            "website": care_home.website,
            "address": care_home.full_address,
        }
        return Response(data)

    @action(detail=False, methods=["get"], url_path="search")
    def search(self, request):
        """Search care homes by query parameter."""
        query = request.query_params.get("q", "")
        if query:
            care_homes = self.queryset.filter(
                Q(name__icontains=query)
                | Q(address__icontains=query)
                | Q(town__name__icontains=query)
            )
        else:
            care_homes = self.queryset.none()

        serializer = CareHomeListSerializer(care_homes, many=True)
        return Response(serializer.data)


class ServiceTypeViewSet(viewsets.ModelViewSet):
    """ViewSet for ServiceType model."""

    queryset = ServiceType.objects.all()
    serializer_class = ServiceTypeSerializer
    lookup_field = "slug"
    ordering = ["name"]

    def get_permissions(self):
        """Allow read-only access for service types."""
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny]
        return [permissions.IsAuthenticated]
