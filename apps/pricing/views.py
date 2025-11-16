"""Pricing calculator views."""
from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import JsonResponse

from .forms import PricingCalculatorForm


class PricingCalculatorView(FormView):
    """View for pricing calculator."""

    form_class = PricingCalculatorForm
    template_name = "pricing/pricing_calculator.html"
    success_url = reverse_lazy("pricing:calculator")

    def form_valid(self, form):
        """Handle valid form submission and calculate pricing."""
        service_type = form.cleaned_data["service_type"]
        weekly_rate = form.cleaned_data["weekly_rate"]
        weeks = form.cleaned_data["weeks"]

        # Calculate pricing
        total_cost = weekly_rate * weeks
        monthly_cost = (weekly_rate * 52) / 12
        daily_cost = weekly_rate / 7

        # Store calculation results in context
        self.extra_context = {
            "calculation": {
                "service_type": dict(form.fields["service_type"].choices)[
                    service_type
                ],
                "weekly_rate": weekly_rate,
                "weeks": weeks,
                "total_cost": total_cost,
                "monthly_cost": monthly_cost,
                "daily_cost": daily_cost,
            },
            "calculated": True,
        }

        messages.success(
            self.request, f"Calculated cost for {weeks} weeks of care."
        )

        # If AJAX request, return JSON
        if self.request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse(
                {
                    "success": True,
                    "calculation": {
                        "service_type": dict(form.fields["service_type"].choices)[
                            service_type
                        ],
                        "weekly_rate": float(weekly_rate),
                        "weeks": weeks,
                        "total_cost": float(total_cost),
                        "monthly_cost": float(monthly_cost),
                        "daily_cost": float(daily_cost),
                    },
                }
            )

        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        """Add extra context for template."""
        context = super().get_context_data(**kwargs)
        if hasattr(self, "extra_context"):
            context.update(self.extra_context)
        return context


