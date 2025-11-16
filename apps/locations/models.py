from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class RegionManager(models.Manager):
    """Custom manager for Region queries."""

    def with_care_homes(self):
        """Get regions that have care homes."""
        return self.filter(
            id__in=models.Subquery(
                models.CareHome.objects.filter(
                    town__county__region=models.OuterRef("pk")
                ).values("town__county__region")
            )
        ).distinct()

    def by_slug(self, slug):
        """Get region by slug."""
        return self.get(slug=slug)


class Region(models.Model):
    """UK Region for geographic organization."""

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    objects = RegionManager()

    class Meta:
        verbose_name = "Region"
        verbose_name_plural = "Regions"
        ordering = ["order", "name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("locations:region_detail", args=[self.slug])


class CountyManager(models.Manager):
    """Custom manager for County queries."""

    def by_region(self, region_slug):
        """Get counties in a specific region."""
        return self.filter(region__slug=region_slug)

    def with_care_homes(self):
        """Get counties that have care homes."""
        return self.filter(
            id__in=models.Subquery(
                models.CareHome.objects.filter(
                    town__county=models.OuterRef("pk")
                ).values("town__county")
            )
        ).distinct()


class County(models.Model):
    """UK County for geographic organization."""

    region = models.ForeignKey(
        Region, on_delete=models.CASCADE, related_name="counties"
    )
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    objects = CountyManager()

    class Meta:
        verbose_name = "County"
        verbose_name_plural = "Counties"
        ordering = ["name"]
        unique_together = [["region", "slug"]]

    def __str__(self):
        return f"{self.name}, {self.region.name}"

    def get_absolute_url(self):
        return reverse("locations:county_detail", args=[self.region.slug, self.slug])


class TownManager(models.Manager):
    """Custom manager for Town queries."""

    def by_county(self, county_slug):
        """Get towns in a specific county."""
        return self.filter(county__slug=county_slug)

    def with_care_homes(self):
        """Get towns that have care homes."""
        return self.filter(
            id__in=models.Subquery(models.CareHome.objects.values("town"))
        ).distinct()

    def by_region(self, region_slug):
        """Get towns in a specific region."""
        return self.filter(county__region__slug=region_slug)


class Town(models.Model):
    """UK Town for geographic organization."""

    county = models.ForeignKey(County, on_delete=models.CASCADE, related_name="towns")
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    objects = TownManager()

    class Meta:
        verbose_name = "Town"
        verbose_name_plural = "Towns"
        ordering = ["name"]
        unique_together = [["county", "slug"]]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse(
            "locations:town_detail",
            args=[self.county.region.slug, self.county.slug, self.slug],
        )

    @property
    def full_name(self):
        """Get full name including county."""
        return f"{self.name}, {self.county.name}"
