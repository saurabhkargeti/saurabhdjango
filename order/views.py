from cart.models import Cart,CartItem
from cart.views import _cart_id
from .forms import OrderForm
from .models import Order,Ordered_Item
from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required

def Process_order(request):
    total = 0
    tax = 0
    sub_total = 0

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            cart = _cart_id(request)
            cart_item = CartItem.objects.filter(cart=cart)
            for item in cart_item:
                total += item.quantity * item.product.price
            tax = total * 0.1
            sub_total = total + tax
            if request.user.is_authenticated:
                order.user = request.user
            order.amount = total
            order.tax = tax
            order.gross_amount = sub_total
            order.save()


            for item in cart_item:
                ordered_item=Ordered_Item()
                ordered_item.order=order
                ordered_item.product=item.product
                ordered_item.quantity=item.quantity
                ordered_item.rate=item.product.price
                ordered_item.total=item.product.price*item.quantity
                ordered_item.save()
            for item in cart_item:
                item.delete()


            return redirect("complete_order", order_id=order.id)
    else:
        form = OrderForm()
    context = {'form': form}
    return render(request, 'placeorder.html', context)


def complete_order(request,order_id):
    order=Order.objects.get(id=order_id)
    context={'order':order}
    return render (request,'invoice.html',context)


@ login_required(login_url='signin')
def order_history(request):
    order=Order.objects.filter(user=request.user)
    context={'order':order}
    return render (request,"order_history.html",context)

@ login_required(login_url='signin')  
def track_order(request,order_id):
    order=Order.objects.get(id=order_id)
    context={'order':order}
    return render (request,"track_order.html",context)