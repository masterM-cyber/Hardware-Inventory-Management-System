from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'category',
        'purchase_price',
        'selling_price',
        'quantity',
        'minimum_stock'
    )

    search_fields = ('name', 'category')

    list_filter = ('category',)