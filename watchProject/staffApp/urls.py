from django.urls import path
from . import views

urlpatterns = [
    path("add_product/", views.add_product_view, name="add_product"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("manage_products/", views.manage_products_view, name="manage_products"),
    path("update/<i>/", views.update_product_view, name="update"),
    path("delete/<i>/", views.delete_product_view, name="delete"),
    path("total_users/", views.total_users_view, name="total_users"),
]