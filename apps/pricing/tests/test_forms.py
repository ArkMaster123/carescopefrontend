"""Tests for Pricing forms."""
import pytest
from apps.pricing.forms import PricingCalculatorForm


@pytest.mark.unit
class TestPricingCalculatorForm:
    """Test Pricing Calculator form."""

    def test_valid_pricing_form(self):
        """Test valid pricing form submission."""
        form_data = {
            "service_type": "residential",
            "weekly_rate": 800.00,
            "weeks": 52,
        }
        form = PricingCalculatorForm(data=form_data)
        assert form.is_valid()

    def test_pricing_form_invalid_rate(self):
        """Test pricing form with negative rate."""
        form_data = {
            "service_type": "residential",
            "weekly_rate": -100.00,
            "weeks": 52,
        }
        form = PricingCalculatorForm(data=form_data)
        assert not form.is_valid()
        assert "weekly_rate" in form.errors

    def test_pricing_form_zero_rate(self):
        """Test pricing form with zero rate."""
        form_data = {
            "service_type": "residential",
            "weekly_rate": 0,
            "weeks": 52,
        }
        form = PricingCalculatorForm(data=form_data)
        assert not form.is_valid()


