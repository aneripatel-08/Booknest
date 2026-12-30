from django.shortcuts import render
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from dashboard.decorators import admin_required
from orders.models import Order, OrderItem
from books.models import Book, Category
from accounts.models import User
import json

@admin_required
def analytics_view(request):
    # Total Revenue
    total_revenue = Order.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    active_users_count = User.objects.filter(is_banned=False).count()
    banned_users_count = User.objects.filter(is_banned=True).count()
    
    # Popular Books (Top 5 by order count)
    popular_books_qs = Book.objects.annotate(orders_count=Count('orderitem')).order_by('-orders_count')[:5]
    book_titles = [b.title for b in popular_books_qs]
    book_orders = [b.orders_count for b in popular_books_qs]

    # Category Sales Breakdown
    categories_qs = Category.objects.annotate(book_count=Count('books')).order_by('-book_count')
    cat_names = [c.name for c in categories_qs]
    cat_counts = [c.book_count for c in categories_qs]

    context = {
        'total_revenue': total_revenue,
        'active_users_count': active_users_count,
        'banned_users_count': banned_users_count,
        'book_titles_json': json.dumps(book_titles),
        'book_orders_json': json.dumps(book_orders),
        'cat_names_json': json.dumps(cat_names),
        'cat_counts_json': json.dumps(cat_counts),
        'popular_books': popular_books_qs,
    }
    return render(request, 'dashboard/analytics/analytics.html', context)

@admin_required
def sales_report_view(request):
    orders = Order.objects.all().order_by('-created_at')
    total_revenue = orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    return render(request, 'dashboard/analytics/sales_report.html', {'orders': orders, 'total_revenue': total_revenue})

@admin_required
def active_users_report_view(request):
    active_users = User.objects.filter(is_banned=False).annotate(order_count=Count('orders')).order_by('-date_joined')
    return render(request, 'dashboard/analytics/active_users_report.html', {'active_users': active_users})
