from django.db import models
from django.conf import settings
from books.models import Book

class Cart(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Cart for {self.user.username}"

    @property
    def total_price(self):
        return sum(item.subtotal for item in self.items.all())

    @property
    def total_items(self):
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    ITEM_TYPES = (
        ('BUY', 'Purchase'),
        ('RENT', 'Rent'),
    )
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    item_type = models.CharField(max_length=10, choices=ITEM_TYPES, default='BUY')
    quantity = models.PositiveIntegerField(default=1)
    rent_duration_months = models.PositiveIntegerField(default=1, help_text="Rental duration in months (min 1)")

    class Meta:
        unique_together = ('cart', 'book', 'item_type')

    def __str__(self):
        return f"{self.book.title} ({self.item_type})"

    @property
    def unit_price(self):
        if self.item_type == 'RENT':
            return self.book.rent_price_per_month * self.rent_duration_months
        return self.book.price

    @property
    def subtotal(self):
        return self.unit_price * self.quantity
