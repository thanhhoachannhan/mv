"""Email service using SMTP."""
import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings

logger = logging.getLogger(__name__)


class EmailService:
    """Service for sending emails via SMTP."""

    def __init__(self):
        self.smtp_host = settings.SMTP_HOST
        self.smtp_port = settings.SMTP_PORT
        self.smtp_user = settings.SMTP_USER
        self.smtp_password = settings.SMTP_PASSWORD
        self.from_email = settings.SMTP_FROM

    async def send_email(self, to: str, subject: str, body: str, html: bool = False):
        """Send email via SMTP."""
        try:
            msg = MIMEMultipart('alternative')
            msg['From'] = self.from_email
            msg['To'] = to
            msg['Subject'] = subject

            if html:
                msg.attach(MIMEText(body, 'html'))
            else:
                msg.attach(MIMEText(body, 'plain'))

            # Skip sending if SMTP not configured
            if not self.smtp_user or not self.smtp_password:
                logger.info(f"[MOCK] Email would be sent to {to}: {subject}")
                return

            with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                server.starttls()
                server.login(self.smtp_user, self.smtp_password)
                server.send_message(msg)
            
            logger.info(f"Email sent to {to}: {subject}")
        except Exception as e:
            logger.error(f"Failed to send email: {e}")

    async def send_order_confirmation(self, order_data: dict):
        """Send order confirmation email."""
        to = order_data.get('customer_email', 'customer@example.com')
        subject = f"Order Confirmation - {order_data.get('order_number')}"
        body = f"""
        Thank you for your order!
        
        Order Number: {order_data.get('order_number')}
        Total: ${order_data.get('total_amount', 0):.2f}
        
        We'll send you a shipping confirmation when your order ships.
        """
        
        await self.send_email(to, subject, body)

