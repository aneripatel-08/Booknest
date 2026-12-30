from django.shortcuts import render
from books.models import Book, Category

def splash_view(request):
    """
    Splash Screen removed -> directly render home.
    """
    return home_view(request)

def home_view(request):
    """
    Landing/Home page after splash.
    Featured books, live swap feed ticker, category grid, trending books with Buy/Rent tags.
    """
    trending_books = Book.objects.all().order_by('-created_at')[:8]
    categories = Category.objects.all()
    
    # Mock live swap feed ticker items
    swap_feed = [
        {"user": "Amit (Mumbai)", "action": "requested", "book": "Atomic Habits"},
        {"user": "Priya (Delhi)", "action": "swapped", "book": "The Silent Patient"},
        {"user": "Sita (Bangalore)", "action": "requested", "book": "The Alchemist"},
        {"user": "Rahul (Pune)", "action": "rented", "book": "Dune"},
        {"user": "Ananya (Kolkata)", "action": "swapped", "book": "1984"},
    ]

    context = {
        'trending_books': trending_books,
        'categories': categories,
        'swap_feed': swap_feed,
    }
    return render(request, 'home.html', context)
