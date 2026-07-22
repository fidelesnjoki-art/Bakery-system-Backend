from django.contrib import admin

from django.contrib import admin
from .models import Category, Product, Inventory, Sale

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price')
    list_filter = ('category',)

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'quantity', 'unit')

@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('product', 'quantity_sold', 'payment_method', 'total_price', 'sold_at')
    list_filter = ('payment_method', 'sold_at')
    readonly_fields = ('total_price', 'sold_at')