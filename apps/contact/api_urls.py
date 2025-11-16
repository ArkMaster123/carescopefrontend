"""Contact API URL configuration."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import ContactViewSet

router = DefaultRouter()
router.register(r"", ContactViewSet, basename="contact")

app_name = "contact_api"

urlpatterns = [
    path("", include(router.urls)),
]


