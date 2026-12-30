from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from dashboard.decorators import admin_required
from accounts.models import User

@admin_required
def manage_users_view(request):
    query = request.GET.get('q', '')
    users = User.objects.all().order_by('-date_joined')
    
    if query:
        users = users.filter(
            Q(username__icontains=query) |
            Q(email__icontains=query) |
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query)
        )

    context = {
        'users': users,
        'query': query,
    }
    return render(request, 'dashboard/users/manage_users.html', context)

@admin_required
def user_detail_view(request, user_id):
    target_user = get_object_or_404(User, id=user_id)
    user_orders = target_user.orders.order_by('-created_at')
    user_rentals = target_user.rentals.order_by('-start_date')

    context = {
        'target_user': target_user,
        'user_orders': user_orders,
        'user_rentals': user_rentals,
    }
    return render(request, 'dashboard/users/user_detail.html', context)

@admin_required
def toggle_user_ban_view(request, user_id):
    if request.method == 'POST':
        target_user = get_object_or_404(User, id=user_id)
        if target_user == request.user:
            messages.error(request, "You cannot ban your own administrator account!")
            return redirect('manage_users')

        target_user.is_banned = not target_user.is_banned
        target_user.save()
        
        status_str = "banned" if target_user.is_banned else "unbanned"
        messages.success(request, f"User '{target_user.username}' has been {status_str} successfully.")
    
    return redirect('manage_users')
