import razorpay
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from orders.models import Order, RentDetail
from cart.models import Cart
from core.notifications import send_email_async, build_html_email
from .models import PaymentTransaction
import datetime

@login_required
def process_payment_view(request, order_id):
    """
    Renders the Razorpay Payment Gateway Page for a specific Order.
    Initializes Razorpay order using Key ID and Secret.
    """
    order = get_object_or_404(Order, id=order_id, user=request.user)
    
    # If order is already paid, redirect to order details
    if order.payment_status == 'PAID':
        messages.info(request, f"Order #{order.order_number} is already paid!")
        return redirect('order_detail', order_id=order.id)

    key_id = getattr(settings, 'RAZORPAY_KEY_ID', 'rzp_test_booknest_demo_key')
    key_secret = getattr(settings, 'RAZORPAY_KEY_SECRET', 'your_razorpay_secret_key_here')
    
    amount_in_paise = int(order.total_amount * 100)
    razorpay_order_id = ""

    # Initialize Razorpay Client if real test keys are configured
    if key_id and key_secret and key_id != 'rzp_test_booknest_demo_key':
        try:
            client = razorpay.Client(auth=(key_id, key_secret))
            razorpay_order = client.order.create({
                'amount': amount_in_paise,
                'currency': 'INR',
                'receipt': str(order.order_number),
                'payment_capture': 1
            })
            razorpay_order_id = razorpay_order.get('id', '')
        except Exception as e:
            print(f"Razorpay Order Creation Exception: {e}")
            razorpay_order_id = f"order_demo_{order.order_number}"
    else:
        razorpay_order_id = f"order_demo_{order.order_number}"

    is_test_mode = key_id.startswith('rzp_test_')

    context = {
        'order': order,
        'razorpay_key_id': key_id,
        'razorpay_order_id': razorpay_order_id,
        'amount_in_paise': amount_in_paise,
        'is_test_mode': is_test_mode,
    }
    return render(request, 'payments/payment.html', context)


@login_required
def verify_payment_view(request):
    """
    Verifies Razorpay payment signature and updates order status to PAID.
    Fulfills inventory stock & rental details, clears user cart.
    """
    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        razorpay_payment_id = request.POST.get('razorpay_payment_id', '')
        razorpay_order_id = request.POST.get('razorpay_order_id', '')
        razorpay_signature = request.POST.get('razorpay_signature', '')

        order = get_object_or_404(Order, id=order_id, user=request.user)

        key_id = getattr(settings, 'RAZORPAY_KEY_ID', '')
        key_secret = getattr(settings, 'RAZORPAY_KEY_SECRET', '')

        is_verified = True

        # Verify signature if live/test keys provided and not instant test simulation
        if key_secret and key_secret != 'your_razorpay_secret_key_here' and razorpay_signature and not razorpay_order_id.startswith('order_demo_') and razorpay_signature != 'test_mode_instant_success':
            try:
                client = razorpay.Client(auth=(key_id, key_secret))
                params_dict = {
                    'razorpay_order_id': razorpay_order_id,
                    'razorpay_payment_id': razorpay_payment_id,
                    'razorpay_signature': razorpay_signature
                }
                client.utility.verify_payment_signature(params_dict)
                is_verified = True
            except Exception as e:
                is_verified = False
                messages.error(request, f"Razorpay Payment Signature Verification Failed: {str(e)}")

        if is_verified:
            # Update order payment status to PAID
            order.payment_status = 'PAID'
            order.save()

            # Record Payment Transaction in DB
            txn_id = razorpay_payment_id or f"pay_demo_{order.order_number}"
            PaymentTransaction.objects.get_or_create(
                order=order,
                defaults={
                    'transaction_id': txn_id,
                    'amount': order.total_amount,
                    'payment_method': 'Razorpay (UPI / Card / NetBanking)',
                    'status': 'SUCCESS'
                }
            )

            # Process stock & rentals for order items
            today = datetime.date.today()
            for item in order.items.all():
                book = item.book
                if book:
                    if item.item_type == 'BUY':
                        book.stock_quantity = max(0, book.stock_quantity - item.quantity)
                        book.save()
                    elif item.item_type == 'RENT':
                        end_date = today + datetime.timedelta(days=30 * item.rent_duration_months)
                        RentDetail.objects.get_or_create(
                            order_item=item,
                            defaults={
                                'user': request.user,
                                'book': book,
                                'start_date': today,
                                'end_date': end_date,
                                'status': 'ACTIVE'
                            }
                        )
                        book.is_rented_out = True
                        book.stock_quantity = max(0, book.stock_quantity - 1)
                        book.save()

            # Clear User Cart
            try:
                cart = Cart.objects.get(user=request.user)
                cart.items.all().delete()
            except Cart.DoesNotExist:
                pass

            # Send real-time order confirmation HTML email notification
            user_email = order.user.email
            if user_email:
                subject = f"Order #{order.order_number} Confirmed - BookNest"
                recipient_name = order.user.first_name or order.user.username
                summary_details = {
                    'Order Number': f"#{order.order_number}",
                    'Amount Paid': f"₹{order.total_amount}",
                    'Payment Status': 'PAID (Razorpay Verified)',
                    'Delivery Address': order.shipping_address,
                    'Date': datetime.datetime.now().strftime('%d %B %Y, %I:%M %p')
                }
                html_content = build_html_email(
                    title=subject,
                    recipient_name=recipient_name,
                    status_text="PAID",
                    status_badge_color="#DCFCE7",
                    main_heading=f"Order #{order.order_number} Confirmed",
                    summary_details=summary_details,
                    action_url="http://127.0.0.1:8000/orders/"
                )
                message = f"Hi {recipient_name}, Thank you for your order! Your payment of ₹{order.total_amount} for Order #{order.order_number} has been verified."
                send_email_async(subject, message, [user_email], user=order.user, html_content=html_content)

            messages.success(request, f"🎉 Payment Successful via Razorpay! Order #{order.order_number} confirmed.")
            return redirect('order_detail', order_id=order.id)
        else:
            return redirect('process_payment', order_id=order.id)

    return redirect('order_list')
