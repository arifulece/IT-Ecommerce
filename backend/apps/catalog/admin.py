from django.contrib import admin
from .models import Category, Brand, Product, ProductImage, Review


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "is_service_category", "order")
    list_filter = ("is_service_category", "parent")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    ordering = ("order", "name")


@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name", "category", "brand", "condition", "price",
        "stock_quantity", "status", "is_featured", "created_at",
    )
    list_filter = ("category", "condition", "status", "is_featured", "brand")
    search_fields = ("name", "short_description", "description")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("price", "stock_quantity", "status", "is_featured")
    inlines = [ProductImageInline]
    fieldsets = (
        (None, {"fields": ("name", "slug", "category", "brand", "status", "is_featured")}),
        ("Condition & Pricing", {
            "fields": ("condition", "condition_notes", "price", "compare_at_price", "stock_quantity", "warranty_text")
        }),
        ("Details", {"fields": ("short_description", "description", "specs")}),
    )


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("product", "user", "rating", "created_at")
    list_filter = ("rating",)
