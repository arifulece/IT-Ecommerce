from django.db import models
from django.contrib.auth.models import User


class SellRequest(models.Model):
    DEVICE_LAPTOP = "laptop"
    DEVICE_DESKTOP = "desktop"
    DEVICE_PRINTER = "printer"
    DEVICE_UPS = "ups"
    DEVICE_OTHER = "other"
    DEVICE_CHOICES = [
        (DEVICE_LAPTOP, "Laptop"),
        (DEVICE_DESKTOP, "Desktop"),
        (DEVICE_PRINTER, "Printer"),
        (DEVICE_UPS, "UPS"),
        (DEVICE_OTHER, "Other"),
    ]

    CONDITION_CHOICES = [
        ("excellent", "Excellent - like new"),
        ("good", "Good - light use, works fine"),
        ("fair", "Fair - visible wear, works fine"),
        ("faulty", "Faulty / Not working"),
    ]

    STATUS_NEW = "new"
    STATUS_REVIEWING = "reviewing"
    STATUS_OFFER_SENT = "offer_sent"
    STATUS_ACCEPTED = "accepted"
    STATUS_COMPLETED = "completed"
    STATUS_REJECTED = "rejected"
    STATUS_CHOICES = [
        (STATUS_NEW, "New Request"),
        (STATUS_REVIEWING, "Under Review"),
        (STATUS_OFFER_SENT, "Offer Sent"),
        (STATUS_ACCEPTED, "Accepted"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_REJECTED, "Rejected"),
    ]

    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    device_type = models.CharField(max_length=20, choices=DEVICE_CHOICES)
    brand = models.CharField(max_length=80, blank=True)
    model_name = models.CharField(max_length=120, blank=True)
    purchase_year = models.PositiveIntegerField(null=True, blank=True)
    condition = models.CharField(max_length=20, choices=CONDITION_CHOICES)
    description = models.TextField(blank=True, help_text="Specs, accessories included, known issues")

    expected_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    offered_price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField()
    city = models.CharField(max_length=80)

    photo1 = models.ImageField(upload_to="sell_requests/%Y/%m/", blank=True, null=True)
    photo2 = models.ImageField(upload_to="sell_requests/%Y/%m/", blank=True, null=True)
    photo3 = models.ImageField(upload_to="sell_requests/%Y/%m/", blank=True, null=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    admin_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Sell Request #{self.id} - {self.get_device_type_display()} ({self.full_name})"
