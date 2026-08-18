from django.shortcuts import render
from apps.catalog.models import Product, Category


def home(request):
    context = {
        "featured_products": Product.objects.filter(
            is_featured=True, status=Product.STATUS_PUBLISHED
        ).select_related("brand", "category")[:8],
        "new_arrivals": Product.objects.filter(
            condition=Product.CONDITION_NEW, status=Product.STATUS_PUBLISHED
        ).order_by("-created_at")[:8],
        "used_deals": Product.objects.filter(
            is_used=True, status=Product.STATUS_PUBLISHED
        ).order_by("-created_at")[:8],
        "top_categories": Category.objects.filter(
            parent__isnull=True, is_service_category=False
        )[:8],
    }
    return render(request, "core/home.html", context)


def offers(request):
    products = Product.objects.filter(
        status=Product.STATUS_PUBLISHED, compare_at_price__isnull=False
    ).select_related("brand", "category")
    return render(request, "core/offers.html", {"products": products})


def contact(request):
    return render(request, "core/contact.html")
