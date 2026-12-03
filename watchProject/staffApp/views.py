from django.contrib.auth.models import User
from django.http import HttpResponse
from django.shortcuts import render,redirect
from productsApp.forms import WatchForm
from productsApp.models import Watch
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.
@login_required(login_url="login")
def add_product_view(request):
        form = WatchForm()
        if request.method == "POST":
            form = WatchForm(request.POST, request.FILES)
            if form.is_valid():
                form.save()
                messages.success(request, "Product successfully added")
                return redirect("manage_products")
        template_name = "staffApp/add_product.html"
        context = {"form": form}
        return render(request, template_name, context)

@login_required(login_url="login")
def dashboard_view(request):
    user_count = User.objects.count()
    product_count = Watch.objects.count()
    context = {"user_count": user_count, "product_count": product_count}
    if request.user.is_authenticated and request.user.is_staff:
        return render(request,'staffApp/dashboard.html', context)
    else:
        return HttpResponse("<h1 style='text-align:center; margin-top:50px;'> you are not Authorized to perform this action </h1>")

@login_required(login_url="login")
def manage_products_view(request):
    watches = Watch.objects.all()
    context = {"watches": watches}
    return render(request,'staffApp/manage_products.html', context)

@login_required(login_url="login")
def update_product_view(request,i):
    watch_obj = Watch.objects.get(id=i)
    form = WatchForm(instance=watch_obj)
    if request.method == "POST":
        form = WatchForm(request.POST,instance=watch_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully")
            return redirect("manage_products")
    return render(request,'staffApp/add_product.html',{"form":form})

@login_required(login_url="login")
def delete_product_view(request,i):
    watch_obj = Watch.objects.get(id=i)
    if request.method == "POST":
        watch_obj.delete()
        messages.success(request, "Product deleted successfully")
        return redirect("manage_products")
    return render(request,'staffApp/delete_product.html',{"watch":watch_obj})

@login_required(login_url="login")
def total_users_view(request):
    users = User.objects.filter(is_superuser=False)
    context = {"users": users}
    return render(request,'staffApp/total_users.html',context)
