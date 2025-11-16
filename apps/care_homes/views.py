from django.shortcuts import get_object_or_404, render
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.decorators.cache import cache_page
from django.db.models import Q
from .models import CareHome, ServiceType


class CareHomeListView(ListView):
    """Display all care homes with filtering and pagination."""

    model = CareHome
    template_name = "care_homes/care_home_list.html"
    context_object_name = "care_homes"
    paginate_by = 20

    def get_queryset(self):
        """Get queryset from production database."""
        queryset = CareHome.objects.all()

        # Filter by query parameter
        search_query = self.request.GET.get("search")
        if search_query:
            queryset = queryset.search(search_query)

        # Filter by CQC rating
        cqc_rating = self.request.GET.get("cqc_rating")
        if cqc_rating:
            queryset = queryset.with_cqc_rating(cqc_rating)

        # Filter by region
        region = self.request.GET.get("region")
        if region:
            queryset = queryset.by_region(region)
        
        # Filter by rating quality (show top rated by default)
        quality = self.request.GET.get("quality", "all")
        if quality == "top":
            queryset = queryset.top_rated()
        elif quality == "outstanding":
            queryset = queryset.filter(cqc_rating="Outstanding")

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "UK Care Homes"
        context["description"] = "Search and discover care homes across England"
        context["search_query"] = self.request.GET.get("search", "")
        context["service_type"] = self.request.GET.get("service_type", "")
        context["cqc_rating"] = self.request.GET.get("cqc_rating", "")
        context["region"] = self.request.GET.get("region", "")
        return context


class CareHomeDetailView(DetailView):
    """Display individual care home details."""

    model = CareHome
    template_name = "care_homes/care_home_detail.html"
    context_object_name = "care_home"
    lookup_field = "slug"
    
    def get_queryset(self):
        """Get queryset from production database."""
        return CareHome.objects.all()
    
    def get_object(self, queryset=None):
        """Get care home by slugified name."""
        if queryset is None:
            queryset = self.get_queryset()
        
        slug = self.kwargs.get(self.lookup_field)
        # Find care home by matching slugified name
        from django.utils.text import slugify
        care_home = None
        
        # Try exact match first
        for home in queryset:
            if slugify(home.name) == slug:
                care_home = home
                break
        
        if care_home is None:
            from django.http import Http404
            raise Http404("No care home found matching the query")
        
        return care_home

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = self.object.name
        context["description"] = f"{self.object.name} - {self.object.full_address}"
        return context


class FeaturedCareHomesView(ListView):
    """Display featured care homes on homepage."""

    model = CareHome
    template_name = "care_homes/featured_care_homes.html"
    context_object_name = "featured_care_homes"

    def get_queryset(self):
        """Get random featured care homes (top rated)."""
        return CareHome.objects.get_featured(limit=6)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Featured Care Homes"
        context["description"] = "Discover exceptional care homes across England"
        return context


class CareHomesByServiceTypeView(ListView):
    """Display care homes filtered by service type."""

    model = CareHome
    template_name = "care_homes/care_homes_by_service_type.html"
    context_object_name = "care_homes"
    paginate_by = 20

    def get_queryset(self):
        """Get care homes for specific service type."""
        service_type_slug = self.kwargs.get("service_type_slug")
        service_type = get_object_or_404(ServiceType, slug=service_type_slug)

        # Filter by service type from service_types field
        return CareHome.objects.filter(
            service_types__icontains=service_type.name
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        service_type = get_object_or_404(
            ServiceType, slug=self.kwargs.get("service_type_slug")
        )
        context["service_type"] = service_type
        context["title"] = f"{service_type.name} Care Homes"
        context["description"] = f"Find {service_type.name} care homes across England"
        return context
