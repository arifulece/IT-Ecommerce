from django.contrib import admin
from .models import ServiceItem, ServiceBooking


@admin.register(ServiceItem)
class ServiceItemAdmin(admin.ModelAdmin):
    list_display = ("name", "starting_price", "is_active", "order")
    list_editable = ("starting_price", "is_active", "order")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(ServiceBooking)
class ServiceBookingAdmin(admin.ModelAdmin):
    list_display = (
        "id", "service", "full_name", "phone", "preferred_date",
        "preferred_time_slot", "status", "quoted_price", "created_at",
    )
    list_filter = ("status", "service", "preferred_time_slot")
    search_fields = ("full_name", "phone")
    list_editable = ("status", "quoted_price")
