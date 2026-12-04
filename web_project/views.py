from django.shortcuts import render,HttpResponse
from store.models import Product
def home(request):
    product=Product.objects.all()
    context={'product':product}
    return render(request,'home.html',context)
    
    #return HttpResponse("hello! this is my home page")


    
