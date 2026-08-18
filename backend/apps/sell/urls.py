from django.urls import path
from . import views

app_name = "sell"

urlpatterns = [
    path("", views.sell_device, name="sell_device"),
    path("success/<int:pk>/", views.sell_success, name="sell_success"),
]
