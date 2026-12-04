from django.db import models
from store.models import Product
from account.models import Account 
class Cart(models.Model):
    cart_id=models.CharField(max_length=100,unique=True)
    added_on=models.DateTimeField(auto_now_add=True)
    user=models.ForeignKey(Account,blank=True,null=True,on_delete=models.CASCADE)

class CartItem(models.Model):
    product=cart=models.ForeignKey(Product,on_delete=models.CASCADE)
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    is_activate=models.BooleanField(default=True)
   

    def grosstotal(self):
        return self.quantity*self.product.price




