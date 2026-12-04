from django.shortcuts import render
from .models import Product
from django.db.models import Q

# Create your views here.
def store(request,category_slug=None):
    if category_slug!=None:
        product=Product.objects.filter(is_available=True,category__slug=category_slug)
        product_count=product.count()
    else:
        product=Product.objects.filter(is_available=True)
        product_count=product.count()
    context={'product':product,'product_count':product_count}
    return render(request,'store/store.html',context)
   
def product_detail(request,category_slug,product_slug):
    single_product=Product.objects.get(category__slug=category_slug,slug=product_slug)
    context={'single_product':single_product}
    return render(request,'store/productdetail.html',context)

def search(request):
    keyword = request.GET.get('keyword')

    if keyword:
        product = Product.objects.filter(Q(description__icontains=keyword) |Q(product_name__icontains=keyword))

        context = {
            'product': product
        }

        return render(request, 'store/store.html', context)



