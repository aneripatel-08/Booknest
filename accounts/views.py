from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfileForm

from core.notifications import send_email_async

def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            # Send real-time welcome email notification to user's registered email ID
            if user.email:
                subject = f"Welcome to BookNest, {user.first_name or user.username}!"
                message = f"""Dear {user.first_name or user.username},

Welcome to BookNest! Your account has been successfully created with registered email: {user.email}.

Account Overview:
----------------------------------------
- Username: {user.username}
- Registered Email: {user.email}

You can now browse our catalog, buy new and used books, rent books for flexible durations, and track your orders live.

Thank you for joining BookNest!

Warm regards,
BookNest Team
"""
                send_email_async(subject, message, [user.email], user=user)

            messages.success(request, f"You have successfully signed up! Welcome to BookNest, {user.username}.")
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_banned:
                messages.error(request, "Your account has been banned by the administrator. Contact support.")
                return render(request, 'accounts/login.html', {'form': form})
            login(request, user)
            messages.success(request, f"Successfully logged in! Welcome back, {user.username}.")
            next_url = request.GET.get('next', 'home')
            return redirect(next_url)
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = LoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('home')

@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated!")
            return redirect('profile')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, 'accounts/profile.html', {'form': form})
