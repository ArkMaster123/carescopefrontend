"""Contact URL configuration."""
from django.urls import path
from . import views

app_name = "contact"

urlpatterns = [
    path("", views.ContactFormView.as_view(), name="form"),
    path("success/", views.ContactSuccessView.as_view(), name="success"),
    path("list/", views.ContactListView.as_view(), name="list"),
    path("<int:pk>/", views.ContactDetailView.as_view(), name="detail"),
]


