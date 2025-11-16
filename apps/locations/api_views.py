"""Location API views for DRF."""
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import Region, County, Town
from .serializers import (
    RegionSerializer,
    RegionDetailSerializer,
    CountySerializer,
    CountyDetailSerializer,
    TownSerializer,
)


class RegionViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Region model (read-only)."""

    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_serializer_class(self):
        """Return detailed serializer for retrieve action."""
        if self.action == "retrieve":
            return RegionDetailSerializer
        return RegionSerializer

    @action(detail=True, methods=["get"], url_path="counties")
    def counties(self, request, slug=None):
        """Get counties in a specific region."""
        region = self.get_object()
        counties = County.objects.filter(region=region).select_related("region")
        serializer = CountySerializer(counties, many=True)
        return Response(serializer.data)


class CountyViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for County model (read-only)."""

    queryset = County.objects.select_related("region").all()
    serializer_class = CountySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_serializer_class(self):
        """Return detailed serializer for retrieve action."""
        if self.action == "retrieve":
            return CountyDetailSerializer
        return CountySerializer

    def get_queryset(self):
        """Filter by region if provided."""
        queryset = super().get_queryset()
        region_slug = self.request.query_params.get("region", None)
        if region_slug:
            queryset = queryset.filter(region__slug=region_slug)
        return queryset

    @action(detail=True, methods=["get"], url_path="towns")
    def towns(self, request, slug=None):
        """Get towns in a specific county."""
        county = self.get_object()
        towns = Town.objects.filter(county=county).select_related("county")
        serializer = TownSerializer(towns, many=True)
        return Response(serializer.data)


class TownViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Town model (read-only)."""

    queryset = Town.objects.select_related("county__region").all()
    serializer_class = TownSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        """Filter by county if provided."""
        queryset = super().get_queryset()
        county_slug = self.request.query_params.get("county", None)
        region_slug = self.request.query_params.get("region", None)
        if county_slug:
            queryset = queryset.filter(county__slug=county_slug)
        if region_slug:
            queryset = queryset.filter(county__region__slug=region_slug)
        return queryset


