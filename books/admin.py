from django.contrib import admin
from .models import Book, Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'book_count')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'price', 'rent_price_per_month', 'stock_quantity', 'is_available_for_buy', 'is_available_for_rent', 'is_rented_out', 'created_at')
    list_filter = ('category', 'is_available_for_buy', 'is_available_for_rent', 'is_rented_out', 'is_academic', 'created_at')
    search_fields = ('title', 'author', 'isbn')
    list_editable = ('price', 'rent_price_per_month', 'stock_quantity', 'is_available_for_buy', 'is_available_for_rent')
