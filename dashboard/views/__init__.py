from .dashboard_views import admin_home_view
from .user_views import manage_users_view, user_detail_view, toggle_user_ban_view
from .book_views import manage_books_view, add_book_view, edit_book_view, delete_book_view
from .category_views import manage_categories_view, add_category_view, edit_category_view, delete_category_view
from .order_views import (
    manage_orders_view, order_tracking_page_view, update_order_status_view, admin_order_detail_view,
    rent_tracking_view, send_rent_reminder_view, process_admin_return_view
)
