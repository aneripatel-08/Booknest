from django.urls import path
from dashboard.views import (
    admin_home_view,
    manage_users_view, user_detail_view, toggle_user_ban_view,
    manage_books_view, add_book_view, edit_book_view, delete_book_view,
    manage_categories_view, add_category_view, edit_category_view, delete_category_view,
    manage_orders_view, order_tracking_page_view, update_order_status_view, admin_order_detail_view,
    rent_tracking_view, send_rent_reminder_view, process_admin_return_view,
)

urlpatterns = [
    path('', admin_home_view, name='admin_home'),
    
    # User Management
    path('users/', manage_users_view, name='manage_users'),
    path('users/<int:user_id>/', user_detail_view, name='user_detail'),
    path('users/<int:user_id>/ban/', toggle_user_ban_view, name='toggle_user_ban'),
    
    # Book Management
    path('books/', manage_books_view, name='manage_books'),
    path('books/add/', add_book_view, name='add_book'),
    path('books/<int:book_id>/edit/', edit_book_view, name='edit_book'),
    path('books/<int:book_id>/delete/', delete_book_view, name='delete_book'),

    # Category Management
    path('categories/', manage_categories_view, name='manage_categories'),
    path('categories/add/', add_category_view, name='add_category'),
    path('categories/<int:cat_id>/edit/', edit_category_view, name='edit_category'),
    path('categories/<int:cat_id>/delete/', delete_category_view, name='delete_category'),

    # Order Management & Dedicated Tracking Page
    path('orders/', manage_orders_view, name='manage_orders'),
    path('orders/<int:order_id>/', admin_order_detail_view, name='admin_order_detail'),
    path('orders/<int:order_id>/track/', order_tracking_page_view, name='order_tracking_page'),
    path('orders/<int:order_id>/status/', update_order_status_view, name='update_order_status'),

    # Rent Tracking & Email Reminders
    path('rentals/', rent_tracking_view, name='rent_tracking'),
    path('rentals/<int:rent_id>/remind/', send_rent_reminder_view, name='send_rent_reminder'),
    path('rentals/<int:rent_id>/return/', process_admin_return_view, name='process_admin_return'),
]
