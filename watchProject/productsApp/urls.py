from django.urls import path
from . import views

urlpatterns = [
    path("base/", views.base_view, name="base"),
    path("", views.home_view, name="home"),
    path("about/", views.about_view, name="about"),
    path("careers/", views.careers_view, name="careers"),
    path("contact/", views.contact_view, name="contact"),
    path("help/", views.help_view, name="help"),
    path("shop/", views.shop_view, name="shop"),
    path("add_cart/<i>/", views.add_cart_view, name="add_cart"),
    path("cart/", views.cart_view, name="cart"),
    path("remove_cart/<i>/", views.remove_cart_item_view, name="remove_cart"),
    path("cart/increase/<i>", views.increase_cart_item, name="increase"),
    path("cart/decrease/<i>", views.decrease_cart_item, name="decrease"),
    path("checkout/", views.checkout_view, name="checkout"),
    path("my_orders/", views.my_orders_view, name="my_orders"),
    path("orders/<order_id>", views.orders_view, name="orders"),
    path("cancel_order/<order_id>", views.cancel_order_view, name="cancel_order"),
    path("heritage/", views.heritage_view, name="heritage"),
    path("view_details/<i>", views.product_details_view, name="view_details"),
]