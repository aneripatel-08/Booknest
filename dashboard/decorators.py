from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages

def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please log in to access the Admin Dashboard.")
            return redirect('login')
        if not request.user.is_staff:
            messages.error(request, "Access denied. Administrator privileges required.")
            return redirect('home')
        if request.user.is_banned:
            messages.error(request, "Your administrator access has been revoked.")
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return _wrapped_view
