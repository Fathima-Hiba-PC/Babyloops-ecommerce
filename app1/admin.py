from django.contrib import admin

from .models import Brand, Product, Cart


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):

    list_display = ['name']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = [

        'name',
        'price',
        'category',
        'brand'

    ]

    list_filter = ['category']

    search_fields = ['name']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = [
        'product',
        'quantity'
    ]