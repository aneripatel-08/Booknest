from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cart, CartItem
from books.models import Book
import datetime

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    today = datetime.date.today()
    
    # Annotate rent items with estimated return date
    cart_items = []
    for item in cart.items.all().select_related('book'):
        est_return = None
        if item.item_type == 'RENT':
            # Approximately 30 days per month
            est_return = today + datetime.timedelta(days=30 * item.rent_duration_months)
        cart_items.append({
            'item': item,
            'est_return': est_return
        })

    context = {
        'cart': cart,
        'cart_items': cart_items,
    }
    return render(request, 'cart/cart_detail.html', context)

@login_required
def add_to_cart(request, book_id):
    if request.method == 'POST':
        book = get_object_or_404(Book, pk=book_id)
        item_type = request.POST.get('item_type', 'BUY')
        rent_duration = int(request.POST.get('rent_duration', 1))

        # Check stock and rental availability
        if book.stock_quantity <= 0:
            messages.error(request, f"Sorry, '{book.title}' is currently Out of Stock.")
            return redirect('book_detail', pk=book.pk)

        if item_type == 'RENT':
            if book.is_rented_out or not book.is_available_for_rent:
                messages.error(request, f"Sorry, '{book.title}' is Not Available for Rent right now.")
                return redirect('book_detail', pk=book.pk)

        cart, _ = Cart.objects.get_or_create(user=request.user)
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            book=book,
            item_type=item_type,
            defaults={'rent_duration_months': rent_duration, 'quantity': 1}
        )

        if not created:
            if item_type == 'RENT':
                cart_item.rent_duration_months = rent_duration
            else:
                cart_item.quantity += 1
            cart_item.save()

        action_name = "rented" if item_type == 'RENT' else "added for purchase"
        messages.success(request, f"'{book.title}' has been {action_name} to your cart!")
        return redirect('cart_detail')

    return redirect('book_list')

@login_required
def update_cart_item(request, item_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        rent_duration = int(request.POST.get('rent_duration', 1))

        if quantity > 0:
            cart_item.quantity = min(quantity, cart_item.book.stock_quantity)
            if cart_item.item_type == 'RENT':
                cart_item.rent_duration_months = max(1, rent_duration)
            cart_item.save()
            messages.success(request, "Cart updated successfully.")
        else:
            cart_item.delete()
            messages.info(request, "Item removed from cart.")

    return redirect('cart_detail')

@login_required
def remove_cart_item(request, item_id):
    cart_item = get_object_or_404(CartItem, pk=item_id, cart__user=request.user)
    cart_item.delete()
    messages.info(request, "Item removed from cart.")
    return redirect('cart_detail')
