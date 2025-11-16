"""Tests for Contact models."""
import pytest
from django.core.exceptions import ValidationError
from apps.contact.models import Contact
from apps.locations.models import Region


@pytest.mark.django_db
class TestContactModel:
    """Test Contact model."""

    def test_contact_creation(self):
        """Test creating a contact."""
        contact = Contact.objects.create(
            name="John Doe",
            email="john@example.com",
            message="Test message with enough characters",
        )
        assert contact.name == "John Doe"
        assert contact.email == "john@example.com"
        assert contact.is_read is False
        assert str(contact) == "John Doe - john@example.com"

    def test_contact_with_region(self, db):
        """Test contact with region."""
        region = Region.objects.create(name="North West", slug="north-west")
        contact = Contact.objects.create(
            name="Jane Doe",
            email="jane@example.com",
            message="Test message with enough characters",
            region=region,
        )
        assert contact.region == region

    def test_contact_display_name(self):
        """Test contact display name property."""
        contact = Contact.objects.create(
            name="Test User",
            email="test@example.com",
            message="Test message with enough characters",
        )
        assert contact.display_name == "Test User (test@example.com)"

    def test_contact_mark_as_read(self):
        """Test marking contact as read."""
        contact = Contact.objects.create(
            name="Test User",
            email="test@example.com",
            message="Test message with enough characters",
        )
        assert contact.is_read is False
        contact.mark_as_read()
        assert contact.is_read is True

    def test_contact_manager_recent(self):
        """Test Contact manager recent method."""
        Contact.objects.create(
            name="First",
            email="first@example.com",
            message="Test message with enough characters",
        )
        Contact.objects.create(
            name="Second",
            email="second@example.com",
            message="Test message with enough characters",
        )
        recent = Contact.objects.recent()
        assert recent.first().name == "Second"


