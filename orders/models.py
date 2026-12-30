from django.db import models
from django.conf import settings
from books.models import Book
import uuid
import datetime

class Order(models.Model):
    PAYMENT_STATUS_CHOICES = (
        ('PAID', 'Paid'),
        ('PENDING', 'Pending'),
        ('FAILED', 'Failed'),
    )
    ORDER_STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('DISPATCHED', 'Dispatched'),
        ('SHIPPED', 'Shipped'),
        ('DELIVERED', 'Delivered'),
        ('CANCELLED', 'Cancelled'),
    )
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    order_number = models.CharField(max_length=50, unique=True, editable=False)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    shipping_address = models.TextField()
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='PAID')
    order_status = models.CharField(max_length=20, choices=ORDER_STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._previous_order_status = getattr(self, 'order_status', None)

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"BN-{uuid.uuid4().hex[:8].upper()}"
        
        status_changed = bool(self.pk and hasattr(self, '_previous_order_status') and self._previous_order_status and self._previous_order_status != self.order_status)
        super().save(*args, **kwargs)
        self._previous_order_status = self.order_status

        if status_changed:
            self.send_status_update_notification()

    def send_status_update_notification(self):
        try:
            from core.notifications import send_email_async, build_html_email
            user_email = self.user.email
            if user_email:
                new_status_display = self.get_order_status_display()
                subject = f"Order #{self.order_number} Update: {new_status_display} - BookNest"
                recipient_name = self.user.first_name or self.user.username
                
                badge_colors = {
                    'DELIVERED': '#DCFCE7',
                    'SHIPPED': '#DBEAFE',
                    'DISPATCHED': '#FEF3C7',
                    'CANCELLED': '#FEE2E2',
                    'PENDING': '#FEF3C7',
                }
                badge_color = badge_colors.get(self.order_status, '#FEF3C7')

                summary_details = {
                    'Order Number': f"#{self.order_number}",
                    'Current Status': new_status_display,
                    'Total Amount': f"₹{self.total_amount}",
                    'Delivery Address': self.shipping_address,
                    'Date Updated': datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')
                }

                html_content = build_html_email(
                    title=subject,
                    recipient_name=recipient_name,
                    status_text=new_status_display,
                    status_badge_color=badge_color,
                    main_heading=f"Order #{self.order_number} Update",
                    summary_details=summary_details,
                    action_url="http://127.0.0.1:8000/orders/"
                )

                message = f"Hi {recipient_name}, There is a new update regarding your BookNest order #{self.order_number}. Current Status: {new_status_display}."
                send_email_async(subject, message, [user_email], user=self.user, html_content=html_content)
        except Exception as e:
            print(f"Error sending real-time order update email: {e}")

    def __str__(self):
        return f"Order #{self.order_number} by {self.user.username}"


class OrderItem(models.Model):
    ITEM_TYPES = (
        ('BUY', 'Purchase'),
        ('RENT', 'Rent'),
    )
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True)
    item_type = models.CharField(max_length=10, choices=ITEM_TYPES)
    quantity = models.PositiveIntegerField(default=1)
    rent_duration_months = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.item_type} - {self.book.title if self.book else 'Deleted Book'}"


class RentDetail(models.Model):
    RENT_STATUS = (
        ('ACTIVE', 'Active'),
        ('RETURNED', 'Returned'),
        ('OVERDUE', 'Overdue'),
    )
    order_item = models.OneToOneField(OrderItem, on_delete=models.CASCADE, related_name='rent_detail')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='rentals')
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='rentals')
    start_date = models.DateField(auto_now_add=True)
    end_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=RENT_STATUS, default='ACTIVE')

    def __str__(self):
        return f"Rent: {self.book.title} ({self.status})"

    @property
    def is_currently_overdue(self):
        if self.status == 'RETURNED':
            return False
        return datetime.date.today() > self.end_date

    @property
    def days_remaining(self):
        if self.status == 'RETURNED':
            return 0
        diff = (self.end_date - datetime.date.today()).days
        return diff
