"""Custom middleware for CareScope Intelligence."""
import time
from django.utils.deprecation import MiddlewareMixin


class RequestTimeMiddleware(MiddlewareMixin):
    """Middleware to track request processing time."""

    def process_request(self, request):
        """Record request start time."""
        request.start_time = time.time()
        return None

    def process_response(self, request, response):
        """Calculate and log request processing time."""
        if hasattr(request, "start_time"):
            duration = time.time() - request.start_time
            # Log slow requests (optional)
            if duration > 1.0:  # Log requests taking more than 1 second
                import logging

                logger = logging.getLogger(__name__)
                logger.warning(
                    f"Slow request: {request.path} took {duration:.2f}s"
                )
        return response

