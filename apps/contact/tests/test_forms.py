"""Tests for Contact forms."""
import pytest
from apps.contact.forms import ContactForm
from apps.locations.models import Region


@pytest.mark.django_db
class TestContactForm:
    """Test Contact form."""

    def test_valid_contact_form(self):
        """Test valid contact form submission."""
        form_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "message": "This is a test message with enough characters",
        }
        form = ContactForm(data=form_data)
        assert form.is_valid()

    def test_contact_form_invalid_email(self):
        """Test contact form with invalid email."""
        form_data = {
            "name": "John Doe",
            "email": "invalid-email",
            "message": "This is a test message with enough characters",
        }
        form = ContactForm(data=form_data)
        assert not form.is_valid()
        assert "email" in form.errors

    def test_contact_form_short_message(self):
        """Test contact form with message too short."""
        form_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "message": "Short",
        }
        form = ContactForm(data=form_data)
        assert not form.is_valid()
        assert "message" in form.errors

    def test_contact_form_with_region(self, db):
        """Test contact form with region."""
        region = Region.objects.create(name="North West", slug="north-west")
        form_data = {
            "name": "John Doe",
            "email": "john@example.com",
            "message": "This is a test message with enough characters",
            "region": region.id,
        }
        form = ContactForm(data=form_data)
        assert form.is_valid()


