from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from apps.catalog.models import Product
from .cart import Cart
from .forms import CheckoutForm
from .models import Order, OrderItem, Wishlist

DELIVERY_FEE_INSIDE_DHAKA = Decimal("60")
DELIVERY_FEE_OUTSIDE_DHAKA = Decimal("120")


def cart_detail(request):
    cart = Cart(request)
    return render(request, "orders/cart.html", {"cart": cart})


@require_POST
def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id, status=Product.STATUS_PUBLISHED)
    cart = Cart(request)
    quantity = int(request.POST.get("quantity", 1))
    cart.add(product, quantity=quantity)
    messages.success(request, f"{product.name} added to cart.")
    return redirect(request.POST.get("next") or "orders:cart_detail")


@require_POST
def cart_update(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    quantity = int(request.POST.get("quantity", 1))
    cart.update(product, quantity)
    return redirect("orders:cart_detail")


@require_POST
def cart_remove(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = Cart(request)
    cart.remove(product)
    messages.info(request, "Item removed from cart.")
    return redirect("orders:cart_detail")


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Your cart is empty.")
        return redirect("catalog:product_search")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            if request.user.is_authenticated:
                order.user = request.user
            subtotal = cart.get_total()
            delivery_fee = (
                DELIVERY_FEE_INSIDE_DHAKA
                if "dhaka" in order.city.lower()
                else DELIVERY_FEE_OUTSIDE_DHAKA
            )
            order.subtotal = subtotal
            order.delivery_fee = delivery_fee
            order.total = subtotal + delivery_fee
            order.save()

            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item["product"],
                    product_name=item["product"].name,
                    unit_price=item["price"],
                    quantity=item["quantity"],
                )
            cart.clear()
            messages.success(request, "Your order has been placed! We'll call you to confirm.")
            return redirect("orders:order_success", order_id=order.id)
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {"full_name": request.user.get_full_name() or request.user.username, "email": request.user.email}
        form = CheckoutForm(initial=initial)

    return render(request, "orders/checkout.html", {"form": form, "cart": cart})


def order_success(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "orders/order_success.html", {"order": order})


@login_required
@require_POST
def wishlist_toggle(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    item, created = Wishlist.objects.get_or_create(user=request.user, product=product)
    if not created:
        item.delete()
        messages.info(request, "Removed from wishlist.")
    else:
        messages.success(request, "Added to wishlist.")
    return redirect(request.POST.get("next") or "accounts:wishlist")
