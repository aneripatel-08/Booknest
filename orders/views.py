from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from cart.models import Cart
from .models import Order, OrderItem, RentDetail
from .utils import update_overdue_rentals
import datetime

@login_required
def checkout_view(request):
    cart = get_object_or_404(Cart, user=request.user)
    if cart.total_items == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect('book_list')

    if request.method == 'POST':
        address = request.POST.get('shipping_address', request.user.address or 'Address not provided')
        total_amount = cart.total_price

        # Create Order with PENDING status until Razorpay payment succeeds
        order = Order.objects.create(
            user=request.user,
            total_amount=total_amount,
            shipping_address=address,
            payment_status='PENDING'
        )

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                book=item.book,
                item_type=item.item_type,
                quantity=item.quantity,
                rent_duration_months=item.rent_duration_months,
                price=item.unit_price
            )

        # Redirect to Razorpay Gateway Payment Page
        return redirect('process_payment', order_id=order.id)

    context = {'cart': cart}
    return render(request, 'orders/checkout.html', context)

@login_required
def order_list_view(request):
    update_overdue_rentals()
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    
    active_rentals = RentDetail.objects.filter(user=request.user, status__in=['ACTIVE', 'OVERDUE']).select_related('book', 'order_item')
    past_rentals = RentDetail.objects.filter(user=request.user, status='RETURNED').select_related('book', 'order_item')

    context = {
        'orders': orders,
        'active_rentals': active_rentals,
        'past_rentals': past_rentals,
    }
    return render(request, 'orders/order_list.html', context)

@login_required
def order_detail_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    status_steps = [
        {'key': 'PENDING', 'label': 'Order Placed', 'desc': 'Order confirmed'},
        {'key': 'DISPATCHED', 'label': 'Dispatched', 'desc': 'Packed & handed to courier'},
        {'key': 'SHIPPED', 'label': 'Shipped', 'desc': 'In transit to delivery hub'},
        {'key': 'DELIVERED', 'label': 'Delivered', 'desc': 'Package delivered to recipient'},
    ]
    
    status_order_map = {'PENDING': 0, 'DISPATCHED': 1, 'SHIPPED': 2, 'DELIVERED': 3, 'CANCELLED': -1}
    current_step_index = status_order_map.get(order.order_status, 0)
    
    context = {
        'order': order,
        'status_steps': status_steps,
        'current_step_index': current_step_index,
    }
    return render(request, 'orders/order_detail.html', context)

@login_required
def return_rent_book_view(request, rent_id):
    rent = get_object_or_404(RentDetail, id=rent_id, user=request.user)
    if rent.status in ['ACTIVE', 'OVERDUE']:
        rent.status = 'RETURNED'
        rent.return_date = datetime.date.today()
        rent.save()

        # Update book availability
        book = rent.book
        book.is_rented_out = False
        book.stock_quantity += 1
        book.save()

        messages.success(request, f"'{book.title}' has been successfully returned!")
    return redirect('order_list')
