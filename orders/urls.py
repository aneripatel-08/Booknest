from django.urls import path
from . import views

urlpatterns = [
    path('', views.order_list_view, name='order_list'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('<int:order_id>/', views.order_detail_view, name='order_detail'),
    path('return/<int:rent_id>/', views.return_rent_book_view, name='return_rent_book'),
]
