from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from dashboard.decorators import admin_required
from dashboard.forms import AdminBookForm
from books.models import Book, Category

@admin_required
def manage_books_view(request):
    query = request.GET.get('q', '')
    category_id = request.GET.get('category', '')
    
    books = Book.objects.select_related('category').all().order_by('-created_at')

    if category_id:
        books = books.filter(category_id=category_id)

    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query)
        )

    categories = Category.objects.all()

    context = {
        'books': books,
        'categories': categories,
        'query': query,
        'category_id': category_id,
    }
    return render(request, 'dashboard/books/manage_books.html', context)

@admin_required
def add_book_view(request):
    if request.method == 'POST':
        form = AdminBookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save()
            messages.success(request, f"Book '{book.title}' added successfully!")
            return redirect('manage_books')
    else:
        form = AdminBookForm()
    return render(request, 'dashboard/books/add_book.html', {'form': form})

@admin_required
def edit_book_view(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        form = AdminBookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            book = form.save()
            messages.success(request, f"Book '{book.title}' updated successfully!")
            return redirect('manage_books')
    else:
        form = AdminBookForm(instance=book)
    return render(request, 'dashboard/books/edit_book.html', {'form': form, 'book': book})

@admin_required
def delete_book_view(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        title = book.title
        book.delete()
        messages.success(request, f"Book '{title}' deleted successfully.")
        return redirect('manage_books')
    return render(request, 'dashboard/books/delete_confirm.html', {'book': book})
