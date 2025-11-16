"""URL configuration for CareScope Intelligence project."""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.care_homes.urls")),
    path("regions/", include("apps.locations.urls")),
    path("pricing-calculator/", include("apps.pricing.urls")),
    path("contact/", include("apps.contact.urls")),
    path("about/", include("apps.seo.urls")),
    # API endpoints
    path("api/v1/", include("apps.care_homes.api_urls")),
    path("api/v1/locations/", include("apps.locations.api_urls")),
    path("api/v1/contact/", include("apps.contact.api_urls")),
]

if settings.DEBUG:
    urlpatterns += [
        path("__debug__/", include("debug_toolbar.urls")),
    ]

    # Serve media files in development
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    # Serve static files in development
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
