from django.contrib import admin

from .models import OrderModel, Watch, CartModel, OrderItem

# Register your models here.

class WatchAdmin(admin.ModelAdmin):
    list_display = ("watch_name", "price", "material", "warranty", "description", "watch_image")
admin.site.register(Watch, WatchAdmin)


class CartAdmin(admin.ModelAdmin):
    list_display = ("user", "product","quantity", "added_at",)
admin.site.register(CartModel, CartAdmin)

class OrderAdmin(admin.ModelAdmin):
    list_display = ("user", "full_name", "phone", "address", "city", "pincode", "total_amount", "payment_method", "created_at","status")
admin.site.register(OrderModel, OrderAdmin)

class OrderItemAdmin(admin.ModelAdmin):
    list_display = ("order", "product","price", "quantity",)
admin.site.register(OrderItem, OrderItemAdmin)
