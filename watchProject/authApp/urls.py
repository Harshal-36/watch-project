from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("forget_password/", views.forget_password_view, name="forget"),
    path("confirm_password/", views.confirm_password_view, name="confirm_password"),
]