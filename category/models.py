from django.db import models
from django.urls import reverse

# Create your models here.


class Category(models.Model):
    Category_name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(max_length=500)
    image = models.ImageField(upload_to="Image/category")
    is_activate = models.BooleanField(default=True)
    Created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Category_name

    def get_url(self):
        return reverse('product_by_category',args=[self.slug])
