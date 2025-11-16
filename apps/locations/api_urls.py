"""Location API URL configuration."""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import RegionViewSet, CountyViewSet, TownViewSet

router = DefaultRouter()
router.register(r"regions", RegionViewSet, basename="region")
router.register(r"counties", CountyViewSet, basename="county")
router.register(r"towns", TownViewSet, basename="town")

app_name = "locations_api"

urlpatterns = [
    path("", include(router.urls)),
]


