"""Contact views for lead capture."""
from django.views.generic import ListView, DetailView, FormView, TemplateView
from django.urls import reverse_lazy
from django.contrib import messages
from django.conf import settings

from .models import Contact
from .forms import ContactForm
from apps.common.email_service import send_contact_email_via_resend


class ContactListView(ListView):
    """List view for contacts (admin only)."""

    model = Contact
    template_name = "contact/contact_list.html"
    context_object_name = "contacts"
    paginate_by = 20

    def get_queryset(self):
        """Get filtered queryset."""
        queryset = Contact.objects.select_related("region", "care_home")
        is_read = self.request.GET.get("is_read")
        if is_read == "false":
            queryset = queryset.filter(is_read=False)
        elif is_read == "true":
            queryset = queryset.filter(is_read=True)
        return queryset


class ContactDetailView(DetailView):
    """Detail view for a contact."""

    model = Contact
    template_name = "contact/contact_detail.html"
    context_object_name = "contact"

    def get_queryset(self):
        """Get queryset with related objects."""
        return Contact.objects.select_related("region", "care_home")


class ContactFormView(FormView):
    """Form view for contact submission."""

    form_class = ContactForm
    template_name = "contact/contact_form.html"
    success_url = reverse_lazy("contact:success")

    def form_valid(self, form):
        """Handle valid form submission and send email via Resend."""
        contact = form.save()  # Saves to local database via router
        messages.success(
            self.request,
            "Thank you for contacting us! We'll get back to you soon.",
        )

        # Send email notification via Resend
        email_sent = send_contact_email_via_resend(contact)
        if not email_sent:
            # Log but don't fail the form submission
            import logging
            logger = logging.getLogger(__name__)
            logger.warning(f"Failed to send email for contact {contact.id}")

        return super().form_valid(form)

    def form_invalid(self, form):
        """Handle invalid form submission."""
        messages.error(
            self.request, "Please correct the errors below and try again."
        )
        return super().form_invalid(form)


class ContactSuccessView(TemplateView):
    """Success page after contact form submission."""

    template_name = "contact/contact_success.html"


