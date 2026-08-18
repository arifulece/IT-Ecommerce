from django.contrib import admin
from .models import SellRequest


@admin.register(SellRequest)
class SellRequestAdmin(admin.ModelAdmin):
    list_display = (
        "id", "device_type", "brand", "model_name", "condition",
        "full_name", "phone", "expected_price", "offered_price", "status", "created_at",
    )
    list_filter = ("device_type", "condition", "status")
    search_fields = ("full_name", "phone", "brand", "model_name")
    list_editable = ("status", "offered_price")
    readonly_fields = ("created_at", "updated_at")
