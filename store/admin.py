
from django.contrib import admin
from .models import Product
from django.utils.html import format_html

class ProductAdmin(admin.ModelAdmin):
    def picture(request,object):
        return format_html('<img src={} height=40>'.format(object.product_image.url))
    list_display = ( 'product_name','description','picture','stock','price','category','is_available')
    prepopulated_fields = {'slug': ('product_name',)}
    list_filter=('category',)
    list_editable=('is_available',)

admin.site.register(Product,ProductAdmin)
