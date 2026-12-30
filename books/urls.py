from django.urls import path
from . import views, api

urlpatterns = [
    path('', views.book_list_view, name='book_list'),
    path('categories/', views.category_list_view, name='category_list'),
    path('<int:pk>/', views.book_detail_view, name='book_detail'),
    
    # REST API Interface for User Defined Model (Book)
    path('api/', api.book_list_api, name='book_list_api'),
    path('api/<int:pk>/', api.book_detail_api, name='book_detail_api'),
]
