from django.conf import settings
from apps.catalog.models import Category


def site_context(request):
    return {
        "SITE_NAME": settings.SITE_NAME,
        "CURRENCY": settings.CURRENCY,
        "nav_categories": Category.objects.filter(
            parent__isnull=True, is_service_category=False
        ).prefetch_related("children"),
        "service_categories": Category.objects.filter(is_service_category=True),
    }
