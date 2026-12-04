from .models import Cart,CartItem
from .views import _cart_id
from django.db.models import Sum

def cart_count(request):
    cart=_cart_id(request)
    cart_item=CartItem.objects.filter(cart=cart)
    cart_counts=cart_item.aggregate(Sum('quantity'))['quantity__sum'] or 0
    return dict(cart_counts=cart_counts)