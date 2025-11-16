"""Pricing URL configuration."""
from django.urls import path
from . import views

app_name = "pricing"

urlpatterns = [
    path("", views.PricingCalculatorView.as_view(), name="calculator"),
]


