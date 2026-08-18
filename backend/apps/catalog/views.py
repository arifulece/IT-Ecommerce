from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, get_object_or_404

from .models import Category, Product, Brand


PAGE_SIZE = 12


def category_tree_context():
    return Category.objects.filter(parent__isnull=True, is_service_category=False).prefetch_related("children")


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    # include products from this category and its children (if it's a parent)
    child_ids = list(category.children.values_list("id", flat=True))
    category_ids = [category.id] + child_ids

    products = Product.objects.filter(
        category_id__in=category_ids, status=Product.STATUS_PUBLISHED
    ).select_related("brand", "category")

    products = _apply_filters(request, products)

    paginator = Paginator(products, PAGE_SIZE)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "category": category,
        "page_obj": page_obj,
        "brands": Brand.objects.filter(product__category_id__in=category_ids).distinct(),
        "condition_choices": Product.CONDITION_CHOICES,
        "selected_condition": request.GET.get("condition", ""),
        "selected_brand": request.GET.get("brand", ""),
        "min_price": request.GET.get("min_price", ""),
        "max_price": request.GET.get("max_price", ""),
        "sort": request.GET.get("sort", ""),
    }
    return render(request, "catalog/category_detail.html", context)


def used_products(request):
    products = Product.objects.filter(is_used=True, status=Product.STATUS_PUBLISHED).select_related("brand", "category")
    products = _apply_filters(request, products)
    paginator = Paginator(products, PAGE_SIZE)
    page_obj = paginator.get_page(request.GET.get("page"))
    context = {
        "page_obj": page_obj,
        "brands": Brand.objects.filter(product__is_used=True).distinct(),
        "condition_choices": Product.CONDITION_CHOICES,
        "selected_condition": request.GET.get("condition", ""),
        "selected_brand": request.GET.get("brand", ""),
        "min_price": request.GET.get("min_price", ""),
        "max_price": request.GET.get("max_price", ""),
        "sort": request.GET.get("sort", ""),
        "is_used_page": True,
    }
    return render(request, "catalog/category_detail.html", context)


def product_search(request):
    query = request.GET.get("q", "").strip()
    products = Product.objects.filter(status=Product.STATUS_PUBLISHED)
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(short_description__icontains=query) | Q(description__icontains=query)
        )
    products = _apply_filters(request, products)
    paginator = Paginator(products, PAGE_SIZE)
    page_obj = paginator.get_page(request.GET.get("page"))
    context = {
        "page_obj": page_obj,
        "query": query,
        "brands": Brand.objects.all(),
        "condition_choices": Product.CONDITION_CHOICES,
        "selected_condition": request.GET.get("condition", ""),
        "selected_brand": request.GET.get("brand", ""),
        "min_price": request.GET.get("min_price", ""),
        "max_price": request.GET.get("max_price", ""),
        "sort": request.GET.get("sort", ""),
        "is_search_page": True,
    }
    return render(request, "catalog/category_detail.html", context)


def product_detail(request, slug):
    product = get_object_or_404(
        Product.objects.select_related("brand", "category").prefetch_related("images", "reviews"),
        slug=slug,
    )
    related = Product.objects.filter(
        category=product.category, status=Product.STATUS_PUBLISHED
    ).exclude(pk=product.pk)[:4]
    context = {"product": product, "related": related}
    return render(request, "catalog/product_detail.html", context)


def _apply_filters(request, queryset):
    condition = request.GET.get("condition")
    brand = request.GET.get("brand")
    min_price = request.GET.get("min_price")
    max_price = request.GET.get("max_price")
    sort = request.GET.get("sort")

    if condition:
        queryset = queryset.filter(condition=condition)
    if brand:
        queryset = queryset.filter(brand__slug=brand)
    if min_price:
        queryset = queryset.filter(price__gte=min_price)
    if max_price:
        queryset = queryset.filter(price__lte=max_price)

    if sort == "price_asc":
        queryset = queryset.order_by("price")
    elif sort == "price_desc":
        queryset = queryset.order_by("-price")
    elif sort == "newest":
        queryset = queryset.order_by("-created_at")

    return queryset
