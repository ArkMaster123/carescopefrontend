from django.urls import path
from . import views
from .views_home import HomePageView

app_name = "care_homes"

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("care-homes/", views.CareHomeListView.as_view(), name="list"),
    path(
        "care-homes/featured/", views.FeaturedCareHomesView.as_view(), name="featured"
    ),
    path(
        "care-homes/service/<slug:service_type_slug>/",
        views.CareHomesByServiceTypeView.as_view(),
        name="by_service_type",
    ),
    path("care-homes/<slug:slug>/", views.CareHomeDetailView.as_view(), name="detail"),
]
