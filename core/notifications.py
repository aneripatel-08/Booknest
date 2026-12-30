import threading
from django.core.mail import EmailMultiAlternatives, get_connection
from django.conf import settings
from django.utils.html import strip_tags
import logging
import datetime

logger = logging.getLogger(__name__)

def build_html_email(title, recipient_name, status_text, status_badge_color, main_heading, summary_details, action_url="http://127.0.0.1:8000/orders/"):
    """
    Builds clean, responsive, anti-spam HTML email matching BookNest visual design.
    Matches the official BookNest notification template.
    """
    details_html = ""
    for label, val in summary_details.items():
        details_html += f"""
        <tr style="border-bottom: 1px solid #F3F4F6;">
            <td style="padding: 10px 0; font-size: 13px; color: #6B7280; font-weight: 500;">{label}</td>
            <td style="padding: 10px 0; font-size: 14px; color: #2D2D2D; font-weight: 700; text-align: right;">{val}</td>
        </tr>
        """

    button_html = ""
    if action_url:
        button_html = f"""
        <div style="text-align: center; margin-top: 24px;">
            <a href="{action_url}" style="background-color: #D97706; color: #FFFFFF; text-decoration: none; padding: 13px 26px; border-radius: 12px; font-weight: 600; font-size: 14px; display: inline-block; box-shadow: 0 4px 12px rgba(217, 119, 6, 0.25);">
                Track Your Order Live &rarr;
            </a>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{title}</title>
    </head>
    <body style="margin:0; padding:0; background-color:#FAF7F2; font-family:'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color:#2D2D2D;">
        <table width="100%" border="0" cellspacing="0" cellpadding="0" style="background-color:#FAF7F2; padding: 25px 10px;">
            <tr>
                <td align="center">
                    <table width="100%" border="0" cellspacing="0" cellpadding="0" style="max-width:540px; background-color:#FFFFFF; border-radius:24px; padding:32px 26px; border:1.5px solid #E5E7EB; box-shadow:0 8px 25px rgba(107, 79, 58, 0.06);">
                        
                        <!-- Header Logo -->
                        <tr>
                            <td align="center" style="padding-bottom: 20px;">
                                <h1 style="margin:0; font-size:26px; font-weight:700; color:#6B4F3A; letter-spacing:-0.5px;">
                                    Book<span style="color:#D97706;">Nest</span> <span style="font-size:15px; font-weight:500; color:#6B7280;">Notifications</span>
                                </h1>
                            </td>
                        </tr>

                        <!-- Status Pill Badge -->
                        <tr>
                            <td align="center" style="padding-bottom: 16px;">
                                <span style="background-color:{status_badge_color}; color:#B45309; padding:6px 18px; border-radius:20px; font-size:13px; font-weight:700; display:inline-block;">
                                    Status: {status_text}
                                </span>
                            </td>
                        </tr>

                        <!-- Main Heading -->
                        <tr>
                            <td align="left" style="padding-bottom: 10px;">
                                <h2 style="margin:0; font-size:20px; color:#6B4F3A; font-weight:700;">{main_heading}</h2>
                            </td>
                        </tr>

                        <!-- Greeting -->
                        <tr>
                            <td align="left" style="padding-bottom: 16px; font-size:14px; color:#2D2D2D; line-height:1.5;">
                                Hi <strong>{recipient_name}</strong>,
                                <p style="margin: 6px 0 0 0; color:#6B7280; font-size:13px;">
                                    There is an official real-time update regarding your BookNest account.
                                </p>
                            </td>
                        </tr>

                        <!-- Summary Table Card -->
                        <tr>
                            <td align="center">
                                <div style="background-color:#FFFDF9; border:1px solid #F59E0B; border-radius:14px; padding:16px; text-align:left;">
                                    <table width="100%" border="0" cellspacing="0" cellpadding="0">
                                        {details_html}
                                    </table>
                                </div>
                            </td>
                        </tr>

                        <!-- Action Button -->
                        <tr>
                            <td>
                                {button_html}
                            </td>
                        </tr>

                        <!-- Footer -->
                        <tr>
                            <td align="center" style="padding-top: 26px; border-top: 1px solid #E5E7EB; margin-top: 24px; font-size: 11px; color: #9CA3AF; line-height:1.4;">
                                &copy; {datetime.datetime.now().year} BookNest Platform. Official Transactional Order Notification.<br>
                                Every book deserves a second story.
                            </td>
                        </tr>

                    </table>
                </td>
            </tr>
        </table>
    </body>
    </html>
    """
    return html


def send_email_async(subject, message, recipient_list, from_email=None, user=None, html_content=None):
    """
    Dispatches real-time transactional email notifications asynchronously in a background thread.
    Includes anti-spam transactional headers & multipart HTML email formatting.
    """
    if not recipient_list or not recipient_list[0]:
        return

    sender = from_email or getattr(settings, 'DEFAULT_FROM_EMAIL', 'BookNest <notifications@booknest.com>')

    # Create In-App Notification if user model provided
    if user:
        try:
            from core.models import UserNotification
            UserNotification.objects.create(
                user=user,
                title=subject,
                message=strip_tags(message)
            )
        except Exception as e:
            logger.error(f"In-app notification creation error: {str(e)}")

    def _send():
        try:
            host_user = getattr(settings, 'EMAIL_HOST_USER', '')
            host_password = getattr(settings, 'EMAIL_HOST_PASSWORD', '')

            # Transactional Headers to prevent spam filters from misidentifying emails
            headers = {
                'Auto-Submitted': 'auto-generated',
                'X-Auto-Response-Suppress': 'All',
                'Precedence': 'bulk',
                'X-Mailer': 'BookNest Transactional Mailer v2.0'
            }

            from_address = host_user if (host_user and host_user != 'your_gmail_address@gmail.com') else sender

            connection = None
            if host_user and host_password and host_user != 'your_gmail_address@gmail.com':
                connection = get_connection(
                    backend='django.core.mail.backends.smtp.EmailBackend',
                    host=getattr(settings, 'EMAIL_HOST', 'smtp.gmail.com'),
                    port=getattr(settings, 'EMAIL_PORT', 587),
                    username=host_user,
                    password=host_password,
                    use_tls=getattr(settings, 'EMAIL_USE_TLS', True),
                    fail_silently=False
                )

            text_body = strip_tags(message)

            email_msg = EmailMultiAlternatives(
                subject=subject,
                body=text_body,
                from_email=from_address,
                to=recipient_list,
                headers=headers,
                connection=connection
            )

            if html_content:
                email_msg.attach_alternative(html_content, "text/html")

            email_msg.send(fail_silently=False if connection else True)

            safe_subj = subject.encode('ascii', 'ignore').decode('ascii') or subject
            print(f"\n=======================================================")
            print(f"[REAL-TIME TRANSACTIONAL EMAIL DISPATCHED]")
            print(f"To: {recipient_list}")
            print(f"Subject: {safe_subj}")
            print(f"=======================================================\n")

        except Exception as e:
            print(f"\n[EMAIL DISPATCH EXCEPTION]: {str(e)}\n")
            logger.error(f"Failed to dispatch notification to {recipient_list}: {str(e)}")

    thread = threading.Thread(target=_send)
    thread.daemon = True
    thread.start()
