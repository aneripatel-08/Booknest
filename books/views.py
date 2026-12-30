from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Book, Category

def category_list_view(request):
    categories = Category.objects.all().order_by('name')
    return render(request, 'books/category_list.html', {'categories': categories})

def book_list_view(request):
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    mode = request.GET.get('mode', '') # 'buy', 'rent', or 'all'
    
    books = Book.objects.all()
    selected_category = None

    if category_slug:
        selected_category = get_object_or_404(Category, slug=category_slug)
        books = books.filter(category=selected_category)

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query) |
            Q(description__icontains=query)
        )

    if mode == 'buy':
        books = books.filter(is_available_for_buy=True, stock_quantity__gt=0)
    elif mode == 'rent':
        books = books.filter(is_available_for_rent=True, stock_quantity__gt=0, is_rented_out=False)

    categories = Category.objects.all()

    context = {
        'books': books,
        'categories': categories,
        'selected_category': selected_category,
        'query': query,
        'mode': mode,
    }
    return render(request, 'books/book_list.html', context)

def book_detail_view(request, pk):
    book = get_object_or_404(Book, pk=pk)
    related_books = Book.objects.filter(category=book.category).exclude(pk=book.pk)[:4]
    
    context = {
        'book': book,
        'related_books': related_books,
        'durations': [1, 2, 3, 6, 12],
    }
    return render(request, 'books/book_detail.html', context)
