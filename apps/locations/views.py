from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.decorators.cache import cache_page
from .models import Region, County, Town


class RegionListView(ListView):
    """Display all UK regions with care homes."""

    model = Region
    template_name = "locations/region_list.html"
    context_object_name = "regions"

    def get_queryset(self):
        """Only show regions with care homes."""
        return Region.objects.with_care_homes()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "UK Care Home Regions"
        context["description"] = "Browse care homes by region across England"
        return context


class CountyListView(ListView):
    """Display counties in a specific region."""

    model = County
    template_name = "locations/county_list.html"
    context_object_name = "counties"

    def get_queryset(self):
        """Get counties for the specified region."""
        region_slug = self.kwargs.get("region_slug")
        return County.objects.by_region(region_slug)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        region = get_object_or_404(Region, slug=self.kwargs.get("region_slug"))
        context["region"] = region
        context["title"] = f"Care Homes in {region.name}"
        context["description"] = f"Find care homes in {region.name} county"
        return context


class TownListView(ListView):
    """Display towns in a specific county."""

    model = Town
    template_name = "locations/town_list.html"
    context_object_name = "towns"
    paginate_by = 20

    def get_queryset(self):
        """Get towns for the specified county."""
        county_slug = self.kwargs.get("county_slug")
        return Town.objects.by_county(county_slug)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        county = get_object_or_404(County, slug=self.kwargs.get("county_slug"))
        context["county"] = county
        context["region"] = county.region
        context["title"] = f"Care Homes in {county.name}"
        context["description"] = f"Find care homes in towns across {county.name}"
        return context


class RegionDetailView(DetailView):
    """Display region details with counties."""

    model = Region
    template_name = "locations/region_detail.html"
    context_object_name = "region"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["counties"] = County.objects.by_region(self.object.slug)
        context["title"] = f"{self.object.name} Region"
        return context


class CountyDetailView(DetailView):
    """Display county details with towns."""

    model = County
    template_name = "locations/county_detail.html"
    context_object_name = "county"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["towns"] = Town.objects.by_county(self.object.slug)
        context["title"] = f"{self.object.name}, {self.object.region.name}"
        return context


class TownDetailView(DetailView):
    """Display town details with care homes."""

    model = Town
    template_name = "locations/town_detail.html"
    context_object_name = "town"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from apps.care_homes.models import CareHome

        context["care_homes"] = CareHome.objects.by_town(
            self.object.slug
        ).select_related("service_types")
        context["title"] = f"Care Homes in {self.object.name}"
        return context
