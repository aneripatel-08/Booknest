from django.shortcuts import render
from dashboard.decorators import admin_required
from dashboard.utils import get_dashboard_summary
from orders.models import Order
from books.models import Book

@admin_required
def admin_home_view(request):
    summary = get_dashboard_summary()
    recent_orders = Order.objects.order_by('-created_at')[:5]
    low_stock_books = Book.objects.filter(stock_quantity__lte=2)[:5]

    context = {
        'summary': summary,
        'recent_orders': recent_orders,
        'low_stock_books': low_stock_books,
    }
    return render(request, 'dashboard/admin_home.html', context)
