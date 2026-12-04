from django.db import models
from category.models import Category
from django.urls import reverse 
class Product(models.Model):
    product_name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=500)
    product_image = models.ImageField(upload_to="image/Product")
    stock = models.IntegerField()
    price = models.IntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    is_available=models.BooleanField(default=True)
 
    def __str__(self):
        return self.product_name
    
    def get_url(self):
        return reverse ('product_detail',args=[self.category.slug,self.slug])

    
