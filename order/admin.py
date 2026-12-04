from django.contrib import admin
from .models import Order
from django.utils.html import format_html


class OrderAdmin(admin.ModelAdmin):
  
    list_display=('id','first_name','last_name','email','address','user','amount','tax','gross_amount','order_status','order_on')
    list_filter=('is_active','order_status')
    list_editable=('order_status',)

admin.site.register(Order,OrderAdmin)


