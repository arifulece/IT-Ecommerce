from rest_framework.routers import DefaultRouter
from .api_views import CategoryViewSet, ProductViewSet, BrandViewSet

router = DefaultRouter()
router.register("categories", CategoryViewSet, basename="api-category")
router.register("brands", BrandViewSet, basename="api-brand")
router.register("products", ProductViewSet, basename="api-product")

urlpatterns = router.urls
