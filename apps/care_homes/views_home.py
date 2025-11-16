from django.shortcuts import render
from django.views.generic import TemplateView
from django.db.models import Count
from apps.care_homes.models import CareHome


class HomePageView(TemplateView):
    """Homepage with featured care homes and regions."""

    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # In debug mode, provide sample data if no production DB
        from django.conf import settings
        if settings.DEBUG:
            # Sample data for demo purposes
            context["featured_care_homes"] = []
            context["regions"] = [
                {"name": "North West", "slug": "north-west"},
                {"name": "North East", "slug": "north-east"},
                {"name": "Yorkshire & Humber", "slug": "yorkshire-humber"},
                {"name": "East Midlands", "slug": "east-midlands"},
                {"name": "West Midlands", "slug": "west-midlands"},
                {"name": "East of England", "slug": "east-of-england"},
                {"name": "London", "slug": "london"},
                {"name": "South East", "slug": "south-east"},
                {"name": "South West", "slug": "south-west"},
            ]
            context["total_care_homes"] = 14755
            context["top_rated_count"] = 11543
            context["outstanding_count"] = 629
        else:
            # Get featured care homes (top rated - Outstanding & Good)
            context["featured_care_homes"] = CareHome.objects.get_featured(limit=6)

            # Get unique regions from care homes as simple dicts for template
            regions_data = CareHome.objects.filter(
                region__isnull=False
            ).values('region').distinct()[:12]

            # Convert to list of dicts for template
            context["regions"] = [
                {
                    "name": item["region"],
                    "slug": item["region"].lower().replace(" ", "-").replace("&", "and"),
                }
                for item in regions_data
                if item["region"]
            ]

            # Get stats for homepage
            context["total_care_homes"] = CareHome.objects.count()
            context["top_rated_count"] = CareHome.objects.top_rated().count()
            context["outstanding_count"] = CareHome.objects.filter(cqc_rating="Outstanding").count()

        return context
