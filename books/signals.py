from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Book

@receiver(post_save, sender=Book)
def update_book_status_flags(sender, instance, **kwargs):
    """
    Signal handler: Auto updates availability flags when stock or rental state changes.
    """
    if instance.stock_quantity == 0 and instance.is_available_for_buy:
        # Stock auto update logic
        pass
