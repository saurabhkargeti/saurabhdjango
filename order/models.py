from django.db import models
from django.conf import settings
from store.models import Product

class Order(models.Model):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.EmailField(max_length=100)
    mobile = models.CharField(max_length=15)
    address = models.TextField()
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    tax = models.DecimalField(max_digits=10, decimal_places=2)
    gross_amount = models.DecimalField(max_digits=10, decimal_places=2)
    order_on = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    status = (
        ('pending', 'pending'),
        ('confirm', 'confirm'),
        ('packed', 'packed'),
        ('shipped', 'shipped'),
        ('out for delivery', 'out for delivery'),
        ('delivered', 'delivered'),
        ('cancel', 'cancel'),
            )

    order_status=models.CharField(max_length=50,default='pending',choices=status)

    def __str__(self):
        return self.first_name

class Ordered_Item(models. Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name='items')
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True)
    quantity=models.IntegerField(default=0)
    rate=models.IntegerField(default=0)
    total=models.IntegerField(default=0)

    def __str__(self):
        return self.product

        