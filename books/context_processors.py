from books.models import Category, Book
from django.db.models import Count

def global_counts(request):
    """
    Context processor to provide real-time dynamic counts across all templates.
    Automatically updates when admin adds categories or books.
    """
    return {
        'global_category_count': Category.objects.count(),
        'global_book_count': Book.objects.count(),
    }
