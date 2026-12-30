from django import forms
from books.models import Book, Category

class AdminBookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title', 'author', 'isbn', 'category', 'description',
            'price', 'rent_price_per_month', 'stock_quantity',
            'is_available_for_buy', 'is_available_for_rent', 'is_academic',
            'cover_image', 'cover_url'
        ]
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }

class AdminCategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'description', 'image']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
        }
