from django.contrib import admin
from base.models import Category,Artical

# Register your models here.

# un:admin
# email:admin@gmail.com
# pass:admin


class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'category_name', 'created_at', 'updated_at']

class ArticalAdmin(admin.ModelAdmin):
    list_display=['title','author','Category','updated_at','status','is_treanding','image']
    prepopulated_fields={
        'slug':('title',)
    }
    
admin.site.register(Category, CategoryAdmin)
admin.site.register(Artical, ArticalAdmin)