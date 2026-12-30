from django.urls import path
from . import views

urlpatterns = [
    path('process/<int:order_id>/', views.process_payment_view, name='process_payment'),
    path('verify/', views.verify_payment_view, name='verify_payment'),
]
