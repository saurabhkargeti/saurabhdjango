from django.contrib import admin
from .models import Category
from django.utils.html import format_html


class CategoryAdmin(admin.ModelAdmin):
    def picture(request,object):
        return format_html('<img src={} height=40>'.format(object.image.url))
    list_display=('Category_name','description','picture','is_activate','Created_on')
    prepopulated_fields={'slug':('Category_name',)}
    list_filter=('is_activate',)
    list_editable=('is_activate',)

    picture.short_description = 'image '
   
        


admin.site.register(Category,CategoryAdmin)
