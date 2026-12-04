from django.shortcuts import render,redirect
from store.models import Product
from .models import Cart, CartItem
from order.forms import OrderForm

def _cart_id(request):
    if request.user.is_authenticated:
        cart,created=Cart.objects.get_or_create(user=request.user)
        return cart
    else:
        session_key=request.session.session_key
        if not session_key:
            request.session.create()
            session_key=request.session.session_key

        cart,created=Cart.objects.get_or_create(cart_id=session_key)
        return cart

def add_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    cart = _cart_id(request)

    try:
        cart_item = CartItem.objects.get(
            cart=cart,
            product=product
        )
        cart_item.quantity += 1
        cart_item.save()

    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(
            cart=cart,
            product=product,
            quantity=1
        )

    return redirect('cart')


def delete_cart(request,product_id):
    cart=_cart_id(request)
    product=Product.objects.get(id=product_id)
    cartitem=CartItem.objects.get(cart=cart,product=product)
    if cartitem.quantity > 1:
        cartitem.quantity-=1
        cartitem.save()
    else:
        cartitem.delete()
    return redirect ('cart')


def remove_cart(request,product_id):
    cart=_cart_id(request)
    product=Product.objects.get(id=product_id)
    cartitem=CartItem.objects.get(cart=cart,product=product)
    cartitem.delete()
    return redirect ('cart')




def cart(request):
    total=0
    tax=0
    netamount=0
    cart=_cart_id(request)
    cart_item=CartItem.objects.filter(cart=cart)
    for cartitem in cart_item:
        total+=cartitem.quantity*cartitem.product.price
    tax=total*0.10
    netamount=total+tax
    context={'cart_item':cart_item,'total':total,'tax':tax,'netamount':netamount}
    return render(request,'store/cart.html',context)


def place_order(request):
    total=0
    tax=0
    netamount=0
    cart=_cart_id(request)
    cart_item=CartItem.objects.filter(cart=cart)
    for cartitem in cart_item:
        total+=cartitem.quantity*cartitem.product.price
    tax=total*0.10
    netamount=total+tax
    form=OrderForm()
    context={'cart_item':cart_item,'total':total,'tax':tax,'netamount':netamount,'form':form}
    return render(request,'placeorder.html',context)








