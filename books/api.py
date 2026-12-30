import json
from django.http import JsonResponse, HttpResponseBadRequest, HttpResponseNotFound
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import Book, Category

def serialize_book(book):
    return {
        'id': book.id,
        'title': book.title,
        'author': book.author,
        'isbn': book.isbn,
        'category': {
            'id': book.category.id,
            'name': book.category.name,
            'slug': book.category.slug,
        } if book.category else None,
        'description': book.description,
        'price': float(book.price),
        'rent_price_per_month': float(book.rent_price_per_month),
        'stock_quantity': book.stock_quantity,
        'is_available_for_buy': book.is_available_for_buy,
        'is_available_for_rent': book.is_available_for_rent,
        'is_rented_out': book.is_rented_out,
        'is_academic': book.is_academic,
        'status_tag': book.status_tag,
        'image_url': book.image_display,
        'created_at': book.created_at.isoformat() if book.created_at else None,
    }

@csrf_exempt
@require_http_methods(["GET", "POST"])
def book_list_api(request):
    """
    REST API Interface for Book Model:
    - GET /books/api/ : List books with optional query filters (?q=..., ?category=..., ?mode=...)
    - POST /books/api/ : Create a new book via JSON payload
    """
    if request.method == "GET":
        query = request.GET.get('q', '').strip()
        category_slug = request.GET.get('category', '').strip()
        mode = request.GET.get('mode', '').strip()

        books = Book.objects.select_related('category').all().order_by('-created_at')

        if category_slug:
            books = books.filter(category__slug=category_slug)

        if query:
            books = books.filter(
                Q(title__icontains=query) |
                Q(author__icontains=query) |
                Q(isbn__icontains=query)
            )

        if mode == 'buy':
            books = books.filter(is_available_for_buy=True, stock_quantity__gt=0)
        elif mode == 'rent':
            books = books.filter(is_available_for_rent=True, is_rented_out=False, stock_quantity__gt=0)

        data = [serialize_book(b) for b in books]
        return JsonResponse({'status': 'success', 'count': len(data), 'books': data}, safe=False)

    elif request.method == "POST":
        try:
            payload = json.loads(request.body.decode('utf-8'))
        except (ValueError, UnicodeDecodeError):
            return HttpResponseBadRequest(JsonResponse({'status': 'error', 'message': 'Invalid JSON format'}))

        required_fields = ['title', 'author', 'category_id', 'price', 'rent_price_per_month']
        for field in required_fields:
            if field not in payload:
                return HttpResponseBadRequest(JsonResponse({'status': 'error', 'message': f'Missing required field: {field}'}))

        try:
            category = Category.objects.get(id=payload['category_id'])
        except Category.DoesNotExist:
            return HttpResponseBadRequest(JsonResponse({'status': 'error', 'message': 'Invalid category_id'}))

        book = Book.objects.create(
            title=payload['title'],
            author=payload['author'],
            isbn=payload.get('isbn', ''),
            description=payload.get('description', ''),
            category=category,
            price=payload['price'],
            rent_price_per_month=payload['rent_price_per_month'],
            stock_quantity=payload.get('stock_quantity', 1),
            is_available_for_buy=payload.get('is_available_for_buy', True),
            is_available_for_rent=payload.get('is_available_for_rent', True),
            cover_url=payload.get('cover_url', '')
        )
        return JsonResponse({'status': 'success', 'message': 'Book created successfully', 'book': serialize_book(book)}, status=201)


@csrf_exempt
@require_http_methods(["GET"])
def book_detail_api(request, pk):
    """
    REST API Interface for retrieving a single Book instance:
    - GET /books/api/<id>/ : Details of the specified book
    """
    try:
        book = Book.objects.select_related('category').get(pk=pk)
        return JsonResponse({'status': 'success', 'book': serialize_book(book)})
    except Book.DoesNotExist:
        return HttpResponseNotFound(JsonResponse({'status': 'error', 'message': 'Book not found'}))
