from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path("used-products/", views.used_products, name="used_products"),
    path("search/", views.product_search, name="product_search"),
    path("category/<slug:slug>/", views.category_detail, name="category_detail"),
    path("product/<slug:slug>/", views.product_detail, name="product_detail"),
]
