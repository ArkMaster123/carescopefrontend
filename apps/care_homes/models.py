from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class ServiceTypeManager(models.Manager):
    """Custom manager for ServiceType queries."""

    def get_residential(self):
        return self.filter(name__icontains="residential")

    def get_nursing(self):
        return self.filter(name__icontains="nursing")

    def get_mixed(self):
        return self.filter(name__icontains="mixed")


class ServiceType(models.Model):
    """Service types offered by care homes."""

    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    objects = ServiceTypeManager()

    class Meta:
        verbose_name = "Service Type"
        verbose_name_plural = "Service Types"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("care_homes:by_service_type", args=[self.slug])


class CareHomeManager(models.Manager):
    """Custom manager for CareHome queries following fat models pattern."""

    def get_featured(self, limit=6):
        """Get random featured care homes."""
        return self.filter(cqc_rating__in=["Outstanding", "Good"]).order_by("?")[:limit]

    def by_region(self, region_name):
        """Get care homes in a specific region (using region field)."""
        return self.filter(region=region_name)

    def search(self, query):
        """Search care homes by name or address."""
        return self.filter(
            models.Q(name__icontains=query)
            | models.Q(address__icontains=query)
            | models.Q(region__icontains=query)
            | models.Q(local_authority__icontains=query)
        )

    def with_cqc_rating(self, rating):
        """Filter by CQC rating."""
        return self.filter(cqc_rating=rating)

    def top_rated(self):
        """Get top rated care homes (Outstanding and Good)."""
        return self.filter(cqc_rating__in=["Outstanding", "Good"])


class CareHome(models.Model):
    """
    Care home model mapped to production database table.
    READ-ONLY access only - no writes allowed.
    """

    # Primary identity
    id = models.UUIDField(primary_key=True)
    name = models.CharField(max_length=255)
    cqc_location_id = models.CharField(max_length=100, blank=True, null=True)
    cqc_provider_id = models.CharField(max_length=50, blank=True, null=True)
    care_group_id = models.UUIDField(blank=True, null=True)
    
    # Address and location
    address = models.TextField()
    postcode = models.CharField(max_length=10, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    geographic_area_id = models.UUIDField(blank=True, null=True)
    region = models.CharField(max_length=100, blank=True, null=True)
    local_authority = models.CharField(max_length=100, blank=True, null=True)
    location_score = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    
    # Contact information
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.TextField(blank=True, null=True)
    email_addresses = models.TextField(blank=True, null=True)
    website = models.CharField(max_length=255, blank=True, null=True)
    has_phone = models.BooleanField(blank=True, null=True)
    has_email = models.BooleanField(blank=True, null=True)
    
    # CQC and ratings
    cqc_rating = models.CharField(max_length=50, blank=True, null=True)
    cqc_rating_score = models.IntegerField(blank=True, null=True)
    last_inspection_date = models.DateField(blank=True, null=True)
    next_inspection_date = models.DateField(blank=True, null=True)
    
    # Services and care type
    care_type = models.CharField(max_length=50, blank=True, null=True)
    services = models.JSONField(blank=True, null=True)  # Array field as JSON
    specialties = models.JSONField(blank=True, null=True)  # Array field as JSON
    service_types = models.CharField(max_length=255, blank=True, null=True)
    specialisms_services = models.TextField(blank=True, null=True)
    
    # Capacity and operations
    beds = models.IntegerField(blank=True, null=True)
    occupancy_rate = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    staff_count = models.IntegerField(blank=True, null=True)
    staff_ratio = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    staff_turnover = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    
    # Financial data
    annual_revenue = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    annual_profit = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    profit_margin = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    average_weekly_fee = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    
    # Scoring
    overall_score = models.IntegerField(blank=True, null=True)
    operational_health_score = models.IntegerField(blank=True, null=True)
    financial_health_score = models.IntegerField(blank=True, null=True)
    market_position_score = models.IntegerField(blank=True, null=True)
    
    # Provider information
    provider_name = models.CharField(max_length=255, blank=True, null=True)
    company_name = models.CharField(max_length=255, blank=True, null=True)
    company_number = models.CharField(max_length=20, blank=True, null=True)
    
    # Additional data (JSONB fields)
    directors_data = models.JSONField(blank=True, null=True)
    contact_data = models.JSONField(blank=True, null=True)
    companies_house_data = models.JSONField(blank=True, null=True)
    detailed_info = models.TextField(blank=True, null=True)
    
    # Audit
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)
    source_database = models.CharField(max_length=50, blank=True, null=True)

    objects = CareHomeManager()

    class Meta:
        managed = False  # Don't manage table - it exists in production DB
        db_table = "care_homes"  # Map to production table name
        verbose_name = "Care Home"
        verbose_name_plural = "Care Homes"
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        """Generate URL slug from name for detail view."""
        slug = slugify(self.name)
        return reverse("care_homes:detail", args=[slug])

    @property
    def full_address(self):
        """Get formatted full address."""
        parts = [self.address]
        if self.local_authority:
            parts.append(self.local_authority)
        if self.region:
            parts.append(self.region)
        if self.postcode:
            parts.append(self.postcode)
        return ", ".join(parts)

    @property
    def display_rating(self):
        """Get formatted CQC rating for display."""
        if self.cqc_rating:
            return self.cqc_rating.title()
        return "Not Rated"

    @property
    def is_outstanding(self):
        """Check if care home has Outstanding rating."""
        return self.cqc_rating == "Outstanding"

    @property
    def is_good(self):
        """Check if care home has Good rating."""
        return self.cqc_rating == "Good"

    @property
    def is_top_rated(self):
        """Check if care home is top rated (Outstanding or Good)."""
        return self.cqc_rating in ["Outstanding", "Good"]
