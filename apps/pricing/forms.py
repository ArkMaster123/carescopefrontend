"""Pricing calculator forms."""
from django import forms


class PricingCalculatorForm(forms.Form):
    """Form for pricing calculator."""

    SERVICE_TYPE_CHOICES = [
        ("residential", "Residential Care"),
        ("nursing", "Nursing Care"),
        ("dementia", "Dementia Care"),
        ("respite", "Respite Care"),
    ]

    service_type = forms.ChoiceField(
        choices=SERVICE_TYPE_CHOICES,
        widget=forms.Select(attrs={"class": "form-control"}),
        label="Service Type",
    )
    weekly_rate = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={
                "class": "form-control",
                "placeholder": "e.g., 800.00",
                "step": "0.01",
            }
        ),
        label="Weekly Rate (£)",
        help_text="Enter the weekly care home rate",
    )
    weeks = forms.IntegerField(
        min_value=1,
        max_value=52,
        initial=52,
        widget=forms.NumberInput(
            attrs={"class": "form-control", "min": "1", "max": "52"}
        ),
        label="Number of Weeks",
        help_text="Calculate for how many weeks?",
    )

    def clean_weekly_rate(self):
        """Validate weekly rate is positive."""
        weekly_rate = self.cleaned_data.get("weekly_rate")
        if weekly_rate and weekly_rate <= 0:
            raise forms.ValidationError("Weekly rate must be greater than zero.")
        return weekly_rate


