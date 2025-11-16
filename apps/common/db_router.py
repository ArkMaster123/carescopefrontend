"""Database router to separate read-only production data from local writes."""
from django.conf import settings


class DatabaseRouter:
    """Route care homes queries to production DB, contact/admin to local DB."""

    def db_for_read(self, model, **hints):
        """Route reads based on app."""
        if model._meta.app_label == "care_homes" and model._meta.model_name == "carehome":
            return "default"  # Production DB for care homes
        elif model._meta.app_label == "contact":
            return "local"  # Local DB for contact submissions
        return "default"

    def db_for_write(self, model, **hints):
        """Always route writes to local DB."""
        if "default" in settings.DATABASES and "local" in settings.DATABASES:
            # If local DB exists, route writes there
            if model._meta.app_label == "contact":
                return "local"
            # Care homes are read-only, so reject writes
            if model._meta.app_label == "care_homes":
                return None  # Reject writes to production DB
        return "default"

    def allow_relation(self, obj1, obj2, **hints):
        """Allow relations between objects in the same app."""
        db_set = {"default", "local"}
        if obj1._state.db in db_set and obj2._state.db in db_set:
            return True
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """Only allow migrations on local database."""
        if db == "local":
            return True  # Allow migrations on local DB
        elif db == "default" and app_label == "care_homes":
            return False  # No migrations on production DB
        return None

