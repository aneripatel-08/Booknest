from django.contrib import admin
from .models import Order, OrderItem, RentDetail

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('book', 'item_type', 'quantity', 'rent_duration_months', 'price')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'user', 'total_amount', 'payment_status', 'order_status', 'created_at')
    list_filter = ('order_status', 'payment_status', 'created_at')
    search_fields = ('order_number', 'user__username', 'user__email', 'shipping_address')
    list_editable = ('order_status', 'payment_status')
    inlines = [OrderItemInline]
    ordering = ('-created_at',)

@admin.register(RentDetail)
class RentDetailAdmin(admin.ModelAdmin):
    list_display = ('book', 'user', 'start_date', 'end_date', 'return_date', 'status')
    list_filter = ('status', 'start_date', 'end_date')
    search_fields = ('book__title', 'user__username', 'user__email')
    list_editable = ('status',)
    ordering = ('-start_date',)
