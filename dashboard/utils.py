from django.db.models import Sum, Count
from orders.models import Order, OrderItem, RentDetail
from books.models import Book
from accounts.models import User

def get_dashboard_summary():
    total_sales = Order.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_users = User.objects.count()
    active_users = User.objects.filter(is_banned=False).count()
    total_books = Book.objects.count()
    active_rentals = RentDetail.objects.filter(status='ACTIVE').count()
    overdue_rentals = RentDetail.objects.filter(status='OVERDUE').count()

    popular_books = Book.objects.annotate(order_count=Count('orderitem')).order_by('-order_count')[:5]

    return {
        'total_sales': total_sales,
        'total_users': total_users,
        'active_users': active_users,
        'total_books': total_books,
        'active_rentals': active_rentals,
        'overdue_rentals': overdue_rentals,
        'popular_books': popular_books,
    }
