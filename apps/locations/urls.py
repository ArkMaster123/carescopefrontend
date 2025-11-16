from django.urls import path
from . import views

app_name = "locations"

urlpatterns = [
    path("", views.RegionListView.as_view(), name="regions"),
    path("<slug:region_slug>/", views.CountyListView.as_view(), name="counties"),
    path(
        "<slug:region_slug>/<slug:county_slug>/",
        views.TownListView.as_view(),
        name="towns",
    ),
]
