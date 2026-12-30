from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.conf import settings
from core.notifications import send_email_async, build_html_email
from dashboard.decorators import admin_required
from orders.models import Order, RentDetail
from orders.utils import update_overdue_rentals
import datetime

@admin_required
def manage_orders_view(request):
    """
    All Orders directory page displaying customer orders with key metrics and direct links to dedicated tracking pages.
    """
    update_overdue_rentals()
    orders = Order.objects.select_related('user').prefetch_related('items__book').all().order_by('-created_at')
    
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(order_status=status_filter)

    total_orders_count = Order.objects.count()
    pending_count = Order.objects.filter(order_status='PENDING').count()
    dispatched_count = Order.objects.filter(order_status='DISPATCHED').count()
    shipped_count = Order.objects.filter(order_status='SHIPPED').count()
    delivered_count = Order.objects.filter(order_status='DELIVERED').count()

    context = {
        'orders': orders,
        'status_filter': status_filter,
        'total_orders_count': total_orders_count,
        'pending_count': pending_count,
        'dispatched_count': dispatched_count,
        'shipped_count': shipped_count,
        'delivered_count': delivered_count,
        'ORDER_STATUS_CHOICES': Order.ORDER_STATUS_CHOICES,
    }
    return render(request, 'dashboard/orders/manage_orders.html', context)


@admin_required
def admin_order_detail_view(request, order_id):
    """
    Detailed summary page for a specific order.
    """
    order = get_object_or_404(Order.objects.select_related('user').prefetch_related('items__book'), id=order_id)
    return render(request, 'dashboard/orders/order_detail.html', {'order': order})



@admin_required
def order_tracking_page_view(request, order_id):
    """
    Dedicated Tracking Page for a specific Order displaying step-by-step progress timeline, recipient details, and update actions.
    """
    order = get_object_or_404(Order.objects.select_related('user').prefetch_related('items__book'), id=order_id)
    
    # Calculate step index for visual timeline stepper
    status_steps = ['PENDING', 'DISPATCHED', 'SHIPPED', 'DELIVERED']
    current_step_index = 0
    if order.order_status in status_steps:
        current_step_index = status_steps.index(order.order_status)
    elif order.order_status == 'CANCELLED':
        current_step_index = -1

    context = {
        'order': order,
        'ORDER_STATUS_CHOICES': Order.ORDER_STATUS_CHOICES,
        'current_step_index': current_step_index,
    }
    return render(request, 'dashboard/orders/order_tracking.html', context)


@admin_required
def update_order_status_view(request, order_id):
    """
    Updates order status and dispatches a real-time notification email to the customer's registered email ID.
    """
    if request.method == 'POST':
        order = get_object_or_404(Order, id=order_id)
        new_status = request.POST.get('order_status')
        
        if new_status in dict(Order.ORDER_STATUS_CHOICES):
            order.order_status = new_status
            order.save()
            new_status_display = order.get_order_status_display()
            
            # Send real-time HTML notification email to user's registered email ID
            user_email = order.user.email
            if user_email:
                subject = f"Order #{order.order_number} Update: {new_status_display} - BookNest"
                recipient_name = order.user.first_name or order.user.username
                
                # Dynamic badge color based on status
                badge_colors = {
                    'DELIVERED': '#DCFCE7',
                    'SHIPPED': '#DBEAFE',
                    'DISPATCHED': '#FEF3C7',
                    'CANCELLED': '#FEE2E2',
                    'PENDING': '#FEF3C7',
                }
                badge_color = badge_colors.get(order.order_status, '#FEF3C7')

                summary_details = {
                    'Order Number': f"#{order.order_number}",
                    'Current Status': new_status_display,
                    'Total Amount': f"₹{order.total_amount}",
                    'Delivery Address': order.shipping_address,
                    'Date Updated': datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')
                }

                html_content = build_html_email(
                    title=subject,
                    recipient_name=recipient_name,
                    status_text=new_status_display,
                    status_badge_color=badge_color,
                    main_heading=f"Order #{order.order_number} Update",
                    summary_details=summary_details,
                    action_url="http://127.0.0.1:8000/orders/"
                )

                message = f"Hi {recipient_name}, There is a new update regarding your BookNest order #{order.order_number}. Current Status: {new_status_display}."
                send_email_async(subject, message, [user_email], user=order.user, html_content=html_content)

            messages.success(request, f"Order #{order.order_number} status updated to '{new_status_display}'. Real-time email sent to {user_email or 'customer'}!")
    return redirect('order_tracking_page', order_id=order_id)


@admin_required
def rent_tracking_view(request):
    """
    Rent Tracking Page showing active rental books with return due dates, countdowns, and email reminder triggers.
    """
    update_overdue_rentals()
    
    # Filter only active/overdue rentals by default as requested
    status_filter = request.GET.get('status', 'ACTIVE_ALL')
    
    rentals = RentDetail.objects.select_related('book', 'user', 'order_item').order_by('end_date')
    
    if status_filter == 'ACTIVE_ALL':
        rentals = rentals.filter(status__in=['ACTIVE', 'OVERDUE'])
    elif status_filter == 'ACTIVE':
        rentals = rentals.filter(status='ACTIVE')
    elif status_filter == 'OVERDUE':
        rentals = rentals.filter(status='OVERDUE')
    elif status_filter == 'RETURNED':
        rentals = rentals.filter(status='RETURNED')

    active_count = RentDetail.objects.filter(status='ACTIVE').count()
    overdue_count = RentDetail.objects.filter(status='OVERDUE').count()
    returned_count = RentDetail.objects.filter(status='RETURNED').count()
    total_active_rentals = active_count + overdue_count

    context = {
        'rentals': rentals,
        'status_filter': status_filter,
        'active_count': active_count,
        'overdue_count': overdue_count,
        'returned_count': returned_count,
        'total_active_rentals': total_active_rentals,
    }
    return render(request, 'dashboard/orders/rent_tracking.html', context)


@admin_required
def send_rent_reminder_view(request, rent_id):
    """
    Sends a dedicated Due Date Reminder Email to the customer's registered email ID for their active rental book.
    """
    if request.method == 'POST':
        rental = get_object_or_404(RentDetail.objects.select_related('book', 'user'), id=rent_id)
        user_email = rental.user.email
        due_date_str = rental.end_date.strftime('%d %B %Y') # e.g. 22 August 2026
        
        if user_email:
            subject = f"Rental Due Reminder: '{rental.book.title}' is due on {due_date_str}"
            recipient_name = rental.user.first_name or rental.user.username
            
            summary_details = {
                'Book Title': rental.book.title,
                'Start Date': rental.start_date.strftime('%d %B %Y'),
                'Rental Due Date': due_date_str,
                'Rental Status': rental.get_status_display()
            }

            html_content = build_html_email(
                title=subject,
                recipient_name=recipient_name,
                status_text=f"Due {due_date_str}",
                status_badge_color='#FEF3C7',
                main_heading=f"Rental Due Reminder",
                summary_details=summary_details,
                action_url="http://127.0.0.1:8000/orders/"
            )

            message = f"Hi {recipient_name}, This is a friendly reminder that your rented book '{rental.book.title}' is due on {due_date_str}."
            send_email_async(subject, message, [user_email], user=rental.user, html_content=html_content)
            messages.success(request, f"Due Date reminder email sent to {user_email} for '{rental.book.title}' (Due: {due_date_str})!")
        else:
            messages.warning(request, f"User {rental.user.username} has no registered email address.")
            
    return redirect('rent_tracking')


@admin_required
def process_admin_return_view(request, rent_id):
    if request.method == 'POST':
        rental = get_object_or_404(RentDetail, id=rent_id)
        if rental.status != 'RETURNED':
            rental.status = 'RETURNED'
            rental.return_date = datetime.date.today()
            rental.save()

            # Free up book stock & availability
            book = rental.book
            book.is_rented_out = False
            book.stock_quantity += 1
            book.save()

            messages.success(request, f"Rental for '{book.title}' by {rental.user.username} marked as RETURNED!")
    return redirect('rent_tracking')
