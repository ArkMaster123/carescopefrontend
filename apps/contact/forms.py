"""Contact forms for lead capture."""
from django import forms
from django.core.validators import EmailValidator
from .models import Contact


class ContactForm(forms.ModelForm):
    """Contact form for lead capture."""

    class Meta:
        model = Contact
        fields = ["name", "email", "phone", "message", "region", "care_home"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Your name",
                    "required": True,
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "your.email@example.com",
                    "required": True,
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Optional phone number",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Tell us how we can help...",
                    "required": True,
                }
            ),
            "region": forms.Select(attrs={"class": "form-control"}),
            "care_home": forms.Select(attrs={"class": "form-control"}),
        }

    def __init__(self, *args, **kwargs):
        """Initialize form with optional queryset filters."""
        super().__init__(*args, **kwargs)
        # Make region and care_home optional
        self.fields["region"].required = False
        self.fields["care_home"].required = False
        self.fields["phone"].required = False

    def clean_email(self):
        """Validate email address."""
        email = self.cleaned_data.get("email")
        if email:
            EmailValidator()(email)
        return email

    def clean_message(self):
        """Validate message is not empty and has minimum length."""
        message = self.cleaned_data.get("message")
        if message and len(message.strip()) < 10:
            raise forms.ValidationError(
                "Please provide a more detailed message (at least 10 characters)."
            )
        return message


