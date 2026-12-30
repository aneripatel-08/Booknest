from .models import Cart

def cart_count(request):
    if request.user.is_authenticated:
        cart, created = Cart.objects.get_or_create(user=request.user)
        return {'cart_item_count': cart.total_items, 'cart_obj': cart}
    return {'cart_item_count': 0, 'cart_obj': None}
