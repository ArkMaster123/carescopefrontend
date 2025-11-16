"""Location serializers for DRF API."""
from rest_framework import serializers
from .models import Region, County, Town


class TownSerializer(serializers.ModelSerializer):
    """Serializer for Town model."""

    county_name = serializers.CharField(source="county.name", read_only=True)
    region_name = serializers.CharField(source="county.region.name", read_only=True)

    class Meta:
        model = Town
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "county",
            "county_name",
            "region_name",
        ]


class CountySerializer(serializers.ModelSerializer):
    """Serializer for County model."""

    region_name = serializers.CharField(source="region.name", read_only=True)
    towns_count = serializers.IntegerField(source="towns.count", read_only=True)

    class Meta:
        model = County
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "region",
            "region_name",
            "towns_count",
        ]


class RegionSerializer(serializers.ModelSerializer):
    """Serializer for Region model."""

    counties_count = serializers.IntegerField(source="counties.count", read_only=True)

    class Meta:
        model = Region
        fields = [
            "id",
            "name",
            "slug",
            "description",
            "order",
            "counties_count",
        ]


class CountyDetailSerializer(CountySerializer):
    """Detailed serializer for County with towns."""

    towns = TownSerializer(many=True, read_only=True)

    class Meta(CountySerializer.Meta):
        fields = CountySerializer.Meta.fields + ["towns"]


class RegionDetailSerializer(RegionSerializer):
    """Detailed serializer for Region with counties."""

    counties = CountySerializer(many=True, read_only=True)

    class Meta(RegionSerializer.Meta):
        fields = RegionSerializer.Meta.fields + ["counties"]


