from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from dashboard.decorators import admin_required
from dashboard.forms import AdminCategoryForm
from books.models import Category

@admin_required
def manage_categories_view(request):
    categories = Category.objects.all().order_by('name')
    return render(request, 'dashboard/categories/manage_categories.html', {'categories': categories})

@admin_required
def add_category_view(request):
    if request.method == 'POST':
        form = AdminCategoryForm(request.POST, request.FILES)
        if form.is_valid():
            cat = form.save()
            messages.success(request, f"Category '{cat.name}' added successfully!")
            return redirect('manage_categories')
    else:
        form = AdminCategoryForm()
    return render(request, 'dashboard/categories/add_category.html', {'form': form})

@admin_required
def edit_category_view(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    if request.method == 'POST':
        form = AdminCategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            cat = form.save()
            messages.success(request, f"Category '{cat.name}' updated successfully!")
            return redirect('manage_categories')
    else:
        form = AdminCategoryForm(instance=category)
    return render(request, 'dashboard/categories/edit_category.html', {'form': form, 'category': category})

@admin_required
def delete_category_view(request, cat_id):
    category = get_object_or_404(Category, id=cat_id)
    if request.method == 'POST':
        name = category.name
        category.delete()
        messages.success(request, f"Category '{name}' deleted successfully.")
        return redirect('manage_categories')
    return render(request, 'dashboard/categories/delete_confirm.html', {'category': category})
