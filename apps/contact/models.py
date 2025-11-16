"""Contact models for lead capture."""
from django.db import models
from django.urls import reverse
from django.core.validators import EmailValidator


class ContactManager(models.Manager):
    """Custom manager for Contact queries."""

    def recent(self):
        """Get recent contacts ordered by creation date."""
        return self.order_by("-created_at")

    def by_region(self, region_slug):
        """Get contacts by region slug."""
        return self.filter(region__slug=region_slug)

    def unread(self):
        """Get unread contacts."""
        return self.filter(is_read=False)


class Contact(models.Model):
    """Contact model for lead capture."""

    name = models.CharField(max_length=200)
    email = models.EmailField(validators=[EmailValidator()])
    phone = models.CharField(max_length=30, blank=True)
    message = models.TextField()
    region = models.ForeignKey(
        "locations.Region",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="contacts",
    )
    care_home = models.ForeignKey(
        "care_homes.CareHome",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="contacts",
    )
    is_read = models.BooleanField(default=False)
    notes = models.TextField(blank=True, help_text="Internal notes about this contact")

    # Audit fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ContactManager()

    class Meta:
        verbose_name = "Contact"
        verbose_name_plural = "Contacts"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at"]),
            models.Index(fields=["is_read"]),
            models.Index(fields=["region"]),
        ]

    def __str__(self):
        return f"{self.name} - {self.email}"

    def get_absolute_url(self):
        return reverse("contact:detail", args=[self.pk])

    @property
    def display_name(self):
        """Get formatted display name."""
        return f"{self.name} ({self.email})"

    def mark_as_read(self):
        """Mark contact as read."""
        self.is_read = True
        self.save(update_fields=["is_read"])


