from django.contrib import admin
from .models import Tasks,Product

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'stock', 'created_at']
    search_fields = ['name', 'category']
    list_filter = ['category', 'created_at']

admin.site.register(Product, ProductAdmin)
admin.site.register(Tasks)
