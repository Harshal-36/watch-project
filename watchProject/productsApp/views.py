from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Watch, CartModel, OrderModel, OrderItem
from django.core.mail import send_mail
from django.contrib import messages
from django.db.models import F
from django.conf import settings


def base_view(request):
    template_name = "base.html"
    context = {}
    return render(request, template_name, context)


def home_view(request):
    template_name = "productsApp/home.html"
    products = Watch.objects.all()
    context = {"products": products}
    return render(request, template_name, context)

def heritage_view(request):
    template_name = "productsApp/heritage.html"
    context = {}
    return render(request, template_name, context)

def about_view(request):
    template_name = "productsApp/about.html"
    context = {}
    return render(request, template_name, context)

def careers_view(request):
    template_name = "productsApp/careers.html"
    context = {}
    return render(request, template_name, context)

def contact_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        send_mail(
            "Choronos. Query Related.",
            "Thank you for contacting Choronos.Your response has been received.Our team will contact you later.",
            settings.DEFAULT_FROM_EMAIL,
            [email],
            fail_silently=False,
        )
        show_popup = True
        return render(request, "productsApp/contact.html", {"show_popup": show_popup})

    template_name = "productsApp/contact.html"
    context = {}
    return render(request, template_name, context)

def help_view(request):
    template_name = "productsApp/help.html"
    context = {}
    return render(request, template_name, context)

def shop_view(request):
    template_name = "productsApp/shop.html"
    products = Watch.objects.all()
    context = {"products": products}
    return render(request, template_name, context)

@login_required
def add_cart_view(request, i):
    product = get_object_or_404(Watch, id=i)
    cart_item, created = CartModel.objects.get_or_create(
        user=request.user,
        product=product
    )
    if not created:
        cart_item.quantity = F('quantity') + 1
        cart_item.save()

    messages.success(request, f"{product.watch_name} added to cart.")
    return redirect('cart')


@login_required
def cart_view(request):
    cart_items = CartModel.objects.filter(user=request.user).select_related('product')
    total = sum(item.product.price * item.quantity for item in cart_items)
    context = {
        'cart_items': cart_items,
        'total': total
    }
    return render(request, 'productsApp/cart.html', context)


@login_required
def increase_cart_item(request, i):
    cart_item = get_object_or_404(CartModel, id=i, user=request.user)
    cart_item.quantity = F('quantity') + 1
    cart_item.save()
    return redirect('cart')


@login_required
def decrease_cart_item(request, i):
    cart_item = get_object_or_404(CartModel, id=i, user=request.user)
    if cart_item.quantity > 1:
        cart_item.quantity = F('quantity') - 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart')


@login_required
def remove_cart_item_view(request, i):
    cart_item = get_object_or_404(CartModel, id=i, user=request.user)
    product_name = cart_item.product.watch_name
    cart_item.delete()
    messages.success(request, f"{product_name} removed from your cart.")
    return redirect('cart')

@login_required
def checkout_view(request):
    cart_items = CartModel.objects.filter(user=request.user)
    total = sum(item.total_price() for item in cart_items)
    if not cart_items.exists():
        messages.error(request, "Your cart is empty.")
        return redirect('cart')

    if request.method == 'POST':
        # 1. Capture Form Data
        full_name = request.POST.get('full_name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        city = request.POST.get('city')
        pincode = request.POST.get('pincode')
        payment_method = request.POST.get('payment')

        # 2. Create the Order
        order = OrderModel.objects.create(
            user=request.user,
            full_name=full_name,
            phone=phone,
            address=address,
            city=city,
            pincode=pincode,
            total_amount=total,
            payment_method=payment_method
        )

        # 3. Move Cart items to Order Items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.price, # Record the price now in case it changes later
                quantity=item.quantity
            )
        # 4. Clear the Cart
        cart_items.delete()
        # 5. Redirect to Order Success/Detail page
        messages.success(request,"your order has been placed.")
        return render(request,"productsApp/orders_success.html", {"order_id": order.id})
    return render(request, "productsApp/checkout.html", {'cart_items': cart_items, 'total': total})


@login_required
def my_orders_view(request):
    # Fetch all orders for this user, newest first
    orders = OrderModel.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'productsApp/my_orders.html', {'orders': orders})

@login_required
def orders_view(request, order_id):
    # We use prefetch_related('items__product') to grab the order,
    # all its items, and the watch details in a single efficient query.
    order = get_object_or_404(
        OrderModel.objects.prefetch_related('items__product'),
        id=order_id,
        user=request.user
    )
    context = {
        'order': order
    }
    return render(request, 'productsApp/orders.html', context)
@login_required
def cancel_order_view(request, order_id):
    # Only allow cancellation if the order belongs to the user and is still 'Pending'
    order = get_object_or_404(OrderModel, id=order_id, user=request.user)
    if order.status == 'Pending':
        # Instead of deleting, it's better to change status to 'Cancelled' for records
        order.status = 'Cancelled'
        order.save()
        messages.info(request, f"Order #{order.id} has been cancelled.")
        return redirect('orders', order_id=order.id)
    else:
        messages.error(request, "This order cannot be cancelled as it is already being processed.")
    return redirect('orders', order_id=order.id)

def product_details_view(request,i):
    watch = Watch.objects.get(id=i)
    context = {"watch": watch}
    return render(request, "productsApp/view_product.html", context)

