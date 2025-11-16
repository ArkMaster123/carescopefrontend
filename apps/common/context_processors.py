"""Context processors for global template context."""


def site_info(request):
    """Add site information to template context."""
    return {
        "site_name": "CareScope Intelligence",
        "site_description": "Discover quality care homes across England",
    }

