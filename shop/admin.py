from django.contrib import admin
from .models import Catagory, Product, Cart, Favourite


class CatagoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'created_at')


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'vendor', 'selling_price', 'status', 'trending')


admin.site.register(Catagory, CatagoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Cart)
admin.site.register(Favourite)
