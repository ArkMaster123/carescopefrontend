"""Contact API views for DRF."""
from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings

from .models import Contact
from .serializers import ContactSerializer, ContactCreateSerializer


class ContactViewSet(viewsets.ModelViewSet):
    """ViewSet for Contact model."""

    queryset = Contact.objects.select_related("region", "care_home").all()
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        """Return appropriate serializer based on action."""
        if self.action == "create":
            # Allow public creation but use different serializer
            return ContactCreateSerializer
        return ContactSerializer

    def get_permissions(self):
        """Allow public creation but require auth for other actions."""
        if self.action == "create":
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        """Create a new contact and send email notification."""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        contact = serializer.save()

        # Send email notification
        try:
            send_mail(
                subject=f"New Contact Form Submission from {contact.name}",
                message=f"""
New contact form submission:

Name: {contact.name}
Email: {contact.email}
Phone: {contact.phone or 'Not provided'}
Region: {contact.region.name if contact.region else 'Not specified'}
Care Home: {contact.care_home.name if contact.care_home else 'Not specified'}

Message:
{contact.message}
                """.strip(),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=True,
            )
        except Exception:
            # Fail silently - email is not critical
            pass

        headers = self.get_success_headers(serializer.data)
        return Response(
            {
                "message": "Thank you for contacting us! We'll get back to you soon.",
                "contact": serializer.data,
            },
            status=status.HTTP_201_CREATED,
            headers=headers,
        )

    @action(detail=True, methods=["post"])
    def mark_read(self, request, pk=None):
        """Mark contact as read."""
        contact = self.get_object()
        contact.mark_as_read()
        return Response({"status": "Contact marked as read"})

    @action(detail=False, methods=["get"])
    def unread(self, request):
        """Get unread contacts."""
        unread_contacts = self.queryset.filter(is_read=False)
        serializer = self.get_serializer(unread_contacts, many=True)
        return Response(serializer.data)


