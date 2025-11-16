from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import CareHomeViewSet, ServiceTypeViewSet

router = DefaultRouter()
router.register(r"care-homes", CareHomeViewSet, basename="care-home")
router.register(r"service-types", ServiceTypeViewSet, basename="service-type")

app_name = "api"

urlpatterns = [
    path("", include(router.urls)),
]
