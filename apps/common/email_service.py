"""Email service using Resend for contact form submissions."""
import logging
from django.conf import settings
from decouple import config

logger = logging.getLogger(__name__)

try:
    import resend
    RESEND_AVAILABLE = True
except ImportError:
    RESEND_AVAILABLE = False
    logger.warning("Resend not installed. Email sending will be disabled.")


def send_contact_email_via_resend(contact):
    """
    Send contact form submission email via Resend.
    
    Args:
        contact: Contact model instance with name, email, message, etc.
    
    Returns:
        bool: True if email sent successfully, False otherwise
    """
    if not RESEND_AVAILABLE:
        logger.error("Resend not available. Install resend package.")
        return False
    
    resend_api_key = config("RESEND_API_KEY", default=None)
    if not resend_api_key:
        logger.warning("RESEND_API_KEY not configured in environment")
        return False
    
    try:
        # Initialize Resend client
        from resend import Resend as ResendClient
        resend_client = ResendClient(api_key=resend_api_key)
        
        # Get recipient email from settings or env
        recipient_email = config(
            "CONTACT_EMAIL",
            default=getattr(settings, "DEFAULT_FROM_EMAIL", "contact@example.com")
        )
        
        # Build email content
        subject = f"New Contact Form Submission from {contact.name}"
        
        # Build message body
        message_parts = [
            f"New contact form submission:\n",
            f"\nName: {contact.name}",
            f"Email: {contact.email}",
        ]
        
        if hasattr(contact, 'phone') and contact.phone:
            message_parts.append(f"Phone: {contact.phone}")
        
        if hasattr(contact, 'region') and contact.region:
            message_parts.append(f"Region: {contact.region}")
        
        message_parts.append(f"\nMessage:\n{contact.message}")
        
        message_body = "\n".join(message_parts)
        
        # Send email via Resend
        params = {
            "from": f"CareScope Directory <{getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@carescope.com')}>",
            "to": [recipient_email],
            "subject": subject,
            "text": message_body,
            "reply_to": contact.email,  # Allow replying directly to contact
        }
        
        result = resend_client.emails.send(params)
        
        if result and hasattr(result, 'id'):
            logger.info(f"Contact email sent successfully via Resend. ID: {result.id}")
            return True
        else:
            logger.error(f"Failed to send email via Resend. Response: {result}")
            return False
            
    except Exception as e:
        logger.error(f"Error sending email via Resend: {e}", exc_info=True)
        return False

