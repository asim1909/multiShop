from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'vendor', 'price', 'stock', 'is_active', 'created_at')
    list_filter = ('is_active', 'vendor', 'created_at')
    search_fields = ('name', 'description', 'vendor__shop_name')
