import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.db import transaction

from apps.catalog.models import Category, Brand, Product
from apps.services.models import ServiceItem


CATEGORY_TREE = {
    "Laptop": ["New Laptop", "Used Laptop"],
    "Desktop": ["New Desktop", "Used Desktop"],
    "Printer & Scanner": ["Printer", "Scanner", "MFP"],
    "CCTV & Camera": ["CCTV Camera", "IP Camera", "DVR", "NVR"],
    "Components": ["RAM", "SSD", "HDD", "Processor", "Motherboard", "Power Supply"],
    "UPS & Power": ["UPS", "Used UPS", "UPS Battery", "Adapter"],
    "Networking": ["Router", "Switch", "LAN Cable", "Connector", "Patch Cord"],
    "Accessories": ["Keyboard", "Mouse", "Monitor", "Webcam", "Cables"],
}

SERVICE_ITEMS = [
    ("IT Service", "General IT support and consultancy for home and office."),
    ("Desktop Repair & Servicing", "Diagnosis, repair, and maintenance for desktop computers."),
    ("Laptop Repair & Servicing", "Screen, keyboard, battery, and motherboard-level laptop repair."),
    ("Printer Repair & Servicing", "Repair and maintenance for inkjet, laser, and MFP printers."),
    ("CCTV Installation", "Full CCTV camera setup with DVR/NVR configuration."),
    ("CCTV Repair & Maintenance", "Troubleshooting and maintenance of existing CCTV systems."),
    ("Networking Installation", "LAN/WiFi setup, structured cabling, router and switch config."),
    ("Windows/Linux Installation", "OS installation, driver setup, and software configuration."),
    ("Data Backup & Recovery", "Backup solutions and recovery from failed drives."),
    ("SSD/RAM Upgrade", "Hardware upgrade service for faster performance."),
    ("Computer Cleaning & Maintenance", "Internal cleaning, thermal paste replacement, dust removal."),
    ("On-site IT Support", "Technician visits your home or office for on-site support."),
]

BRANDS = [
    "Dell", "HP", "Lenovo", "Asus", "Acer", "Apple",
    "Canon", "Epson", "Brother", "Hikvision", "Dahua", "CP Plus",
    "TP-Link", "D-Link", "Mikrotik", "Cisco",
    "Kingston", "Samsung", "Western Digital", "Transcend", "Corsair",
    "APC", "Rahimafrooz", "Pulsar",
]


class Command(BaseCommand):
    help = "Seed initial categories, brands, service items, and a superuser."

    @transaction.atomic
    def handle(self, *args, **options):
        self.seed_superuser()
        self.seed_categories()
        self.seed_brands()
        self.seed_services()
        self.stdout.write(self.style.SUCCESS("Seed data created/verified successfully."))

    def seed_superuser(self):
        username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
        email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@example.com")
        password = os.environ.get("DJANGO_SUPERUSER_PASSWORD", "admin12345")
        if not User.objects.filter(username=username).exists():
            User.objects.create_superuser(username=username, email=email, password=password)
            self.stdout.write(self.style.SUCCESS(f"Superuser '{username}' created."))
        else:
            self.stdout.write(f"Superuser '{username}' already exists.")

    def seed_categories(self):
        order = 0
        for parent_name, children in CATEGORY_TREE.items():
            order += 1
            parent, _ = Category.objects.get_or_create(
                name=parent_name, parent=None, is_service_category=False,
                defaults={"order": order},
            )
            for i, child_name in enumerate(children, start=1):
                Category.objects.get_or_create(
                    name=child_name, parent=parent, is_service_category=False,
                    defaults={"order": i},
                )
        self.stdout.write(self.style.SUCCESS("Product categories seeded."))

    def seed_brands(self):
        for name in BRANDS:
            Brand.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS("Brands seeded."))

    def seed_services(self):
        for i, (name, desc) in enumerate(SERVICE_ITEMS, start=1):
            ServiceItem.objects.get_or_create(
                name=name,
                defaults={"short_description": desc, "order": i},
            )
            # Also register as a service-flagged category so it can appear in nav if needed
            Category.objects.get_or_create(
                name=name, parent=None, is_service_category=True,
                defaults={"order": i},
            )
        self.stdout.write(self.style.SUCCESS("Service items seeded."))
