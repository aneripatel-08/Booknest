from django.db import models
from django.utils.text import slugify

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='category_images/', blank=True, null=True)

    class Meta:
        verbose_name_plural = "Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

    @property
    def book_count(self):
        return self.books.count()


class Book(models.Model):
    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    isbn = models.CharField(max_length=20, blank=True, null=True)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='books')
    
    price = models.DecimalField(max_digits=10, decimal_places=2, help_text="Buy price in INR (₹)")
    rent_price_per_month = models.DecimalField(max_digits=10, decimal_places=2, help_text="Rent price per month in INR (₹)")
    stock_quantity = models.PositiveIntegerField(default=5)
    
    is_available_for_buy = models.BooleanField(default=True)
    is_available_for_rent = models.BooleanField(default=True)
    is_academic = models.BooleanField(default=False, help_text="Academic books status updates automatically when rented")
    is_rented_out = models.BooleanField(default=False, help_text="True if currently out on active rental")
    
    cover_image = models.ImageField(upload_to='book_images/', blank=True, null=True)
    cover_url = models.URLField(max_length=500, blank=True, null=True, help_text="Fallback web image URL")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def status_tag(self):
        if self.stock_quantity <= 0:
            return "Out of Stock"
        elif self.is_rented_out or not self.is_available_for_rent:
            return "Not Available for Rent"
        else:
            return "Available"

    @property
    def status_badge_class(self):
        tag = self.status_tag
        if tag == "Available":
            return "badge-available"
        elif tag == "Out of Stock":
            return "badge-outofstock"
        else:
            return "badge-notrentable"

    @property
    def image_display(self):
        if self.cover_image:
            return self.cover_image.url
        elif self.cover_url:
            return self.cover_url
        return "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?auto=format&fit=crop&w=600&q=80"
